"""Prepare new bilingual source pages and insert links into manual HTML sitemaps."""
import html
import json
import re
import yaml
import mistune
from bs4 import BeautifulSoup
from PIL import Image, ImageOps
from common import (arguments, manifest, asset_dir, article_path, url, image_variants,
                    asset_name, LANGS, safe_run)

ESC = lambda s: html.escape(str(s), quote=True)
MD = mistune.create_markdown(escape=True)
SIZES = '(max-width: 865px) 100vw, 865px'


def parse_text(path):
    raw = path.read_text(encoding='utf-8-sig')
    meta = {}
    for label in ('title', 'description'):
        pattern = rf'^<!-- Meta {label}: (.+?) -->\s*$'
        found = re.findall(pattern, raw, re.M)
        if len(found) != 1:
            raise ValueError(f'{path}: need one Meta {label} comment')
        meta['seo_' + label] = found[0]
        raw = re.sub(pattern, '', raw, flags=re.M)
    heads = re.findall(r'^# (.+)$', raw, re.M)
    if len(heads) != 1:
        raise ValueError(f'{path}: need one H1')
    meta['title'] = heads[0]
    raw = re.sub(r'^# .+$', '', raw, count=1, flags=re.M)
    return meta, MD(raw.strip())


def image_info(root, folder, m, v, lang):
    with Image.open(folder / v['source']) as raw:
        w, h = ImageOps.exif_transpose(raw).size
    variants = image_variants(w)
    base = ('../../' if lang == 'uk' else '../') + asset_dir(root, m).relative_to(root).as_posix() + '/'
    files = []
    for width in variants:
        name = asset_name(v['name'], width, w)
        path = asset_dir(root, m) / name
        with Image.open(path) as im:
            if im.format != 'WEBP' or im.size != (width, round(h * width / w)):
                raise ValueError(f'Wrong asset dimensions or format: {path}')
        files.append((width, base + name))
    return dict(src=dict(files)[865], srcset=',\n'.join(f'{path} {width}w' for width, path in files),
                width=865, height=round(h * 865 / w), alt=v['alt'][lang])


def tag(info, hero=False):
    src = '{{ image_src }}' if hero else ESC(info['src'])
    alt = '{{ image_alt }}' if hero else ESC(info['alt'])
    width = '{{ image_width }}' if hero else info['width']
    height = '{{ image_height }}' if hero else info['height']
    prefix = '<div class="post-thumbnail"><img' if hero else '<p><img class="aligncenter size-full"'
    return (f'{prefix}\nsrc="{src}"\nsrcset="{ESC(info["srcset"])}"\n'
            f'sizes="{SIZES}"\nalt="{alt}"\nwidth="{width}"\nheight="{height}"\n'
            + ('fetchpriority="high"' if hero else 'loading="lazy"')
            + '\ndecoding="async" />' + ('</div>' if hero else '</p>'))


def sitemap_edit(path, category_path, slug, title, published):
    raw = path.read_text(encoding='utf-8')
    href = f'../{slug}/'
    soup = BeautifulSoup(raw, 'html.parser')
    if soup.find('a', href=href):
        raise ValueError(f'Link already present: {path}')
    pattern = (r'(<h4>\s*<a\s+href=[\"\']\.\./category/' + re.escape(category_path)
               + r'/[\"\'][^>]*>.*?</a>\s*</h4>\s*<ul>)')
    matches = list(re.finditer(pattern, raw, re.S))
    if len(matches) != 1:
        raise ValueError(f'Expected exactly one category anchor: {path}')
    pos = matches[0].end()
    raw = raw[:pos] + f'\n<li><a href="{href}">{ESC(title)}</a></li>' + raw[pos:]
    raw, count = re.subn(r'(?m)^page_updated: \d{4}-\d{2}-\d{2}$', 'page_updated: ' + published, raw, count=1)
    if count != 1:
        raise ValueError(f'No page_updated field: {path}')
    return raw


def main():
    p = arguments(__doc__)
    p.add_argument('--apply', action='store_true')
    args = p.parse_args()
    root, folder, m = manifest(args)
    for path in (root / 'src').rglob('index.html'):
        if re.search(r'^post_id:\s*' + str(m['post_id']) + r'\s*$', path.read_text(encoding='utf-8-sig'), re.M):
            raise ValueError(f'post_id already used: {path}')
    passport = dict(m['passport'], post_id=m['post_id'], url_ru=url(m, 'ru'), url_uk=url(m, 'uk'))
    if '--' in json.dumps(passport, ensure_ascii=False):
        raise ValueError('Passport contains unsafe HTML comment sequence')
    planned = {}
    structures = []
    for lang in LANGS:
        d = m[lang]
        dest = article_path(root, m, lang)
        if dest.exists() or (root / ('uk' if lang == 'uk' else '') / d['slug'] / 'index.html').exists():
            raise ValueError(f'Article path already exists: {dest}')
        if not (root / 'src' / ('uk' if lang == 'uk' else '') / 'category' / d['category_path'] / 'index.html').is_file():
            raise ValueError(f'Category source not found: {d["category_path"]}')
        meta, body = parse_text(folder / d['markdown'])
        soup = BeautifulSoup(body, 'html.parser')
        structures.append([h.name for h in soup.find_all(['h2','h3','h4'])])
        hero = None
        for v in m['images']:
            info = image_info(root, folder, m, v, lang)
            if v['role'] == 'hero':
                hero = info
            else:
                hits = [h for h in soup.find_all(['h2','h3','h4']) if h.get_text(strip=True) == v['heading'][lang]]
                if len(hits) != 1:
                    raise ValueError(f'Image heading not unique: {lang}: {v["heading"][lang]}')
                hits[0].insert_after(BeautifulSoup(tag(info), 'html.parser'))
        fm = dict(layout='layouts/article-uk.njk' if lang == 'uk' else 'layouts/article.njk',
                  page_updated=m['published'], canonical=url(m, lang), hreflang_ru=url(m,'ru'), hreflang_uk=url(m,'uk'),
                  lang_switch_url=('../../'+m['ru']['slug']+'/' if lang=='uk' else '../uk/'+m['uk']['slug']+'/'),
                  lang=lang+'-UA', post_id=m['post_id'], published=m['published'], category_slug=d['category_slug'],
                  category_title=d['category_title'], category_url='../category/'+d['category_path']+'/', **meta,
                  image_src=hero['src'], image_width=hero['width'], image_height=hero['height'], image_alt=hero['alt'])
        if m.get('shop_opportunities'):
            fm['shop_opportunities'] = m['shop_opportunities']
        front = yaml.safe_dump(fm, allow_unicode=True, sort_keys=False, width=1000)
        pid = m['post_id']
        content = ('---\n'+front+'---\n<!-- ARTICLE_PASSPORT\n'+json.dumps(passport,ensure_ascii=False,indent=2)+'\n-->\n\n'
                   + f'<article id="post-{pid}" class="post-{pid} post type-post status-publish format-standard hentry category-{d["category_slug"]}">\n'
                   + '<div class="article-heading">\n<header class="entry-header"><h1 class="entry-title">{{ title }}</h1></header>\n</div>\n'
                   + tag(hero,True)+'\n<div class="text-holder">\n<div class="entry-content">\n'+str(soup)+'\n</div>\n</div>\n</article>\n')
        planned[dest] = content
        sitemap = root / 'src' / ('uk' if lang == 'uk' else '') / 'html-sitemap' / 'index.html'
        planned[sitemap] = sitemap_edit(sitemap,d['category_path'],d['slug'],meta['title'],m['published'])
    if structures[0] != structures[1]:
        raise ValueError('RU/UA heading hierarchy differs')
    for path, content in planned.items():
        print(f'{path.relative_to(root)}: {len(content.encode("utf-8"))} bytes')
    if args.apply:
        for path, content in planned.items():
            path.parent.mkdir(parents=True,exist_ok=True)
            if path.name == 'index.html' and path.parent.name != 'html-sitemap':
                with path.open('x',encoding='utf-8',newline='\n') as f:
                    f.write(content)
            else:
                path.write_bytes(content.encode('utf-8'))
    print('APPLIED' if args.apply else 'DRY RUN: no files written')


if __name__ == '__main__':
    safe_run(main)
