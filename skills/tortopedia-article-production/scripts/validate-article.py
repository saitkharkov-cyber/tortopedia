"""Read-only checks for a bilingual article; optional generated/production checks."""
import json
import re
from urllib.parse import urljoin, urlparse, unquote
from xml.etree import ElementTree as ET
import yaml
from bs4 import BeautifulSoup
from PIL import Image, ImageOps
from common import arguments, manifest, article_path, url, LANGS, asset_dir, asset_name, image_variants, safe_run


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def main():
    p = arguments(__doc__)
    p.add_argument('--stage', choices=['source','build','production'], default='source')
    args = p.parse_args()
    root, folder, m = manifest(args)
    passports = []
    for lang in LANGS:
        path = article_path(root,m,lang)
        raw = path.read_text(encoding='utf-8')
        front, body = raw.split('---',2)[1:]
        fm = yaml.safe_load(front)
        require(fm['post_id']==m['post_id'] and fm['lang']==lang+'-UA', f'ID/language mismatch: {path}')
        for key, expected in [('canonical',url(m,lang)),('hreflang_ru',url(m,'ru')),('hreflang_uk',url(m,'uk'))]:
            require(fm[key]==expected, f'{key} mismatch: {path}')
        matches = re.findall(r'<!-- ARTICLE_PASSPORT\s*(.*?)\s*-->',body,re.S)
        require(len(matches)==1, f'Passport missing/duplicated: {path}')
        passports.append(json.loads(matches[0]))
        for key in ('image_src','image_alt','image_width','image_height','title'):
            body=body.replace('{{ '+key+' }}',str(fm[key]))
        if args.stage != 'source':
            stage = '_site-pilot' if args.stage == 'build' else ''
            path = article_path(root,m,lang,stage)
            body = path.read_text(encoding='utf-8')
        soup = BeautifulSoup(body,'html.parser')
        article = soup.select_one(f'article#post-{m["post_id"]}')
        require(article is not None and len(article.find_all('h1'))==1, f'Article/H1 mismatch: {path}')
        imgs = article.select('.post-thumbnail img, .entry-content img')
        require(len(imgs)==len(m['images']), f'Unexpected image count: {path}')
        for v in m['images']:
            with Image.open(folder / v['source']) as raw_img:
                w,h=ImageOps.exif_transpose(raw_img).size
            expected = {asset_name(v['name'],x,w):x for x in image_variants(w)}
            selected = [img for img in imgs if img.get('src','').endswith('/'+asset_name(v['name'],865,w))]
            require(len(selected)==1, f'Missing/duplicate image: {v["name"]}')
            img=selected[0]
            require(img.get('alt')==v['alt'][lang], f'Alt mismatch: {v["name"]}')
            require((int(img['width']),int(img['height']))==(865,round(h*865/w)), f'HTML dimensions: {v["name"]}')
            actual={}
            for entry in img['srcset'].split(','):
                link,descriptor=entry.strip().rsplit(None,1)
                u=urlparse(urljoin(url(m,lang),link))
                f=root / unquote(u.path).lstrip('/')
                require(u.netloc=='tortopedia.in.ua' and f.resolve().is_relative_to(asset_dir(root,m).resolve()),f'Wrong image location: {link}')
                width=int(descriptor.removesuffix('w'))
                require(descriptor==f'{width}w' and f.name not in actual,f'Invalid srcset: {link}')
                with Image.open(f) as im:
                    require(im.format=='WEBP' and im.size==(width,round(h*width/w)),f'Invalid image: {f}')
                actual[f.name]=width
            require(actual==expected,f'Srcset mismatch: {v["name"]}')
            require(img.get('sizes')=='(max-width: 865px) 100vw, 865px' and img.get('decoding')=='async',f'Image attrs: {v["name"]}')
            require(img.get('fetchpriority')=='high' if v['role']=='hero' else img.get('loading')=='lazy',f'Loading priority: {v["name"]}')
            if v['role']=='inline':
                preceding=img.find_previous(['h2','h3','h4'])
                require(preceding and preceding.get_text(strip=True)==v['heading'][lang],f'Wrong placement: {v["name"]}')
        if args.stage!='source':
            require(len(soup.select('link[rel="canonical"]'))==1 and soup.select_one('link[rel="canonical"]')['href']==url(m,lang),'Canonical mismatch')
            for key, expected in [('og:url',url(m,lang)),('og:image',urljoin(url(m,lang),fm['image_src']))]:
                tags=soup.select(f'meta[property="{key}"]')
                require(len(tags)==1 and tags[0].get('content')==expected,f'{key} mismatch')
            require(len(soup.select('script[type="application/ld+json"]'))>0,'Missing structured data')
            for l in LANGS:
                require(any(t.get('href')==url(m,l) and t.get('hreflang','').lower().startswith(l) for t in soup.select('link[hreflang]')),f'Missing hreflang {l}')
        stage='src' if args.stage=='source' else ('_site-pilot' if args.stage=='build' else '')
        sitemap=root / stage / ('uk' if lang=='uk' else '') / 'html-sitemap' / 'index.html'
        require(BeautifulSoup(sitemap.read_text(encoding='utf-8'),'html.parser').find('a',href='../'+m[lang]['slug']+'/') is not None,f'Missing HTML sitemap link: {lang}')
        print(f'PASS {lang}: {path.relative_to(root)}')
    require(passports[0]==passports[1],'RU/UA passports differ')
    require(passports[0].get('post_id')==m['post_id'] and passports[0].get('decision')=='GO','Invalid passport ID/decision')
    if args.stage!='source':
        tree=ET.parse(root / ('_site-pilot' if args.stage=='build' else '') / 'sitemap.xml')
        locs={n.text for n in tree.findall('.//{*}loc')}
        require(all(url(m,l) in locs for l in LANGS),'Missing XML sitemap URL')
    print('PASS automated checks; manual editorial, live rendering and Git review still required')


if __name__=='__main__':
    safe_run(main)
