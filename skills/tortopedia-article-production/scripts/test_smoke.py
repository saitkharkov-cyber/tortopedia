"""Synthetic dry-run/apply/validate smoke test; no project files are touched."""
import json
import subprocess
import sys
import tempfile
from pathlib import Path
from PIL import Image

HERE=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as t:
    root=Path(t)
    (root/'package.json').write_text('{}')
    m=json.loads((HERE/'manifest.example.json').read_text(encoding='utf-8'))
    m['text_approved']=True
    m['passport']['decision']='GO'
    for lang in ('ru','uk'):
        d=m[lang]
        base=root/'src'/('uk' if lang=='uk' else '')
        cat=base/'category'/d['category_path']
        cat.mkdir(parents=True)
        (cat/'index.html').write_text('category')
        sm=base/'html-sitemap'
        sm.mkdir()
        (sm/'index.html').write_text(f'---\npage_updated: 2026-01-01\n---\n<h4><a href=\'../category/{d["category_path"]}/\'>Category</a></h4>\n<ul>\n</ul>',encoding='utf-8')
        heading=m['images'][1]['heading'][lang]
        (root/d['markdown']).write_text(f'<!-- Meta title: Title -->\n<!-- Meta description: Description -->\n# Title\n\nIntro\n\n## {heading}\n\n**Food**\n\n1. Step\n',encoding='utf-8')
    for v,w,h in zip(m['images'],[1200,1101],[900,1376]):
        v['approved']=True
        Image.new('RGB',(w,h),'tan').save(root/v['source'])
    path=root/'manifest.json'
    path.write_text(json.dumps(m,ensure_ascii=False),encoding='utf-8')
    def run(script,*args,success=True):
        r=subprocess.run([sys.executable,str(HERE/script),'--root',str(root),'--manifest',str(path),*args],capture_output=True,text=True)
        assert (r.returncode==0)==success, r.stdout+r.stderr
        return r.stdout
    run('prepare-images.py')
    assert not (root/'wp-content').exists()
    run('prepare-images.py','--apply')
    run('create-article.py')
    assert not (root/'src/example-ru').exists()
    run('create-article.py','--apply')
    print(run('validate-article.py'))
    run('create-article.py','--apply',success=False)
    m['images'][0]['approved']=False
    path.write_text(json.dumps(m),encoding='utf-8')
    run('prepare-images.py',success=False)
print('Smoke test PASS: dry run, apply, dimensions, localized pages, sitemaps, duplicate ID and approval guards')
