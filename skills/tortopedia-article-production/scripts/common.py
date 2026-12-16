"""Shared paths and manifest checks for Tortopedia article tools."""
import argparse
import json
import re
from pathlib import Path
from datetime import date

SIZES = (480, 865, 1200)
SITE = 'https://tortopedia.in.ua/'
LANGS = ('ru', 'uk')
SLUG = re.compile(r'[a-z0-9]+(?:-[a-z0-9]+)*\Z')


def arguments(description):
    p = argparse.ArgumentParser(description=description)
    p.add_argument('--root', type=Path, default=Path.cwd())
    p.add_argument('--manifest', type=Path, required=True)
    return p


def read_json(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))


def manifest(args):
    root = args.root.resolve()
    if not (root / 'src').is_dir() or not (root / 'package.json').is_file():
        raise ValueError('Expected Tortopedia repository root')
    path = args.manifest.resolve()
    m = read_json(path)
    if type(m['post_id']) is not int or m['post_id'] <= 0:
        raise ValueError('Invalid post_id')
    date.fromisoformat(m['published'])
    if m.get('text_approved') is not True:
        raise ValueError('Text approval is required')
    if m['passport'].get('decision') != 'GO':
        raise ValueError('ARTICLE_PASSPORT decision must be GO')
    for lang in LANGS:
        d = m[lang]
        for k in ('slug', 'category_slug', 'category_path'):
            if not SLUG.fullmatch(d[k]):
                raise ValueError(f'Invalid {lang}.{k}')
        if not d['category_title'].strip():
            raise ValueError('Missing category title')
    if m['ru']['category_slug'] != m['uk']['category_slug']:
        raise ValueError('Category slugs must match')
    names = set()
    headings = {lang: set() for lang in LANGS}
    if sum(v['role'] == 'hero' for v in m['images']) != 1:
        raise ValueError('Exactly one hero required')
    for v in m['images']:
        if v['role'] not in ('hero', 'inline') or not SLUG.fullmatch(v['name']) or v['name'] in names:
            raise ValueError('Invalid or duplicate image name/role')
        names.add(v['name'])
        if v.get('approved') is not True:
            raise ValueError(f'Image not approved: {v["name"]}')
        for lang in LANGS:
            if not v['alt'][lang].strip():
                raise ValueError('Empty alt')
            if v['role'] == 'inline':
                h = v['heading'][lang]
                if not h or h in headings[lang]:
                    raise ValueError('Duplicate or empty image heading')
                headings[lang].add(h)
    return root, path.parent, m


def article_path(root, m, lang, stage='src'):
    return root / stage / ('uk' if lang == 'uk' else '') / m[lang]['slug'] / 'index.html'


def url(m, lang):
    return SITE + ('uk/' if lang == 'uk' else '') + m[lang]['slug'] + '/'


def asset_dir(root, m):
    return root / 'wp-content' / 'uploads' / m['published'][:7].replace('-', '/')


def image_variants(width):
    if width < 865:
        raise ValueError('Source image width below required 865 px')
    return sorted(set([w for w in SIZES if w < width] + [width]))


def asset_name(name, width, original):
    return name + ('' if width == original else f'-{width}w') + '.webp'


def safe_run(fn):
    try:
        fn()
    except (ValueError, KeyError, OSError, TypeError) as exc:
        raise SystemExit(f'ERROR: {exc}') from None
