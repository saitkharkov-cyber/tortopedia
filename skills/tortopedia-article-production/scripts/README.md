# Technical automation v3 (pilot)

Python 3.10+; from repository root, PowerShell 7:

```powershell
$tools = 'skills/tortopedia-article-production/scripts'
python -m pip install -r "$tools/requirements.txt"
```

Prepare a UTF-8 JSON manifest outside the repository or in a temporary working folder (see `manifest.example.json`). All `source` and `markdown` paths are relative to the manifest directory; absolute paths also work. Fill in real approved text, actual approved images, passport, category and localized heading anchors. Do not mark unapproved material as approved. The tool accepts Markdown with one H1 and the two `<!-- Meta title: ... -->`, `<!-- Meta description: ... -->` comments. It supports one inline per unique H2/H3/H4, immediately after the heading. For complex or repeated heading placement, use manual integration according to the skill. Inspect existing template and category before running.

Run one stage at a time; inspect output before adding `--apply`:

```powershell
python "$tools/prepare-images.py" --manifest D:/work/article/manifest.json
python "$tools/prepare-images.py" --manifest D:/work/article/manifest.json --apply
python "$tools/create-article.py" --manifest D:/work/article/manifest.json
python "$tools/create-article.py" --manifest D:/work/article/manifest.json --apply
python "$tools/validate-article.py" --manifest D:/work/article/manifest.json
npm run build
python "$tools/validate-article.py" --manifest D:/work/article/manifest.json --stage build
```

Images: 480, 865, 1200 widths when smaller than the source, plus actual original width; original uses unsuffixed filename; no upscaling or cropping. Sources below 865 pixels are rejected. EXIF orientation is applied. Quality defaults to 85 (configurable); inspect appearance and weight. Existing differing assets are not overwritten. The same asset paths are reused by RU and UA; alt text is localized. HTML generation uses the existing article layout and updates both source HTML sitemaps by exact category anchors. It refuses already-used IDs and existing article paths. It checks heading hierarchy but does not certify factual translation equivalence. Dry runs do not write files. Apply can still partially write if a filesystem error occurs; inspect git status before retrying. Do not run on an unsynchronized working tree. No git or publish commands are called internally.

After automated checks: manually inspect visual layout, content parity, category/home cards, social preview, structured data and all internal links. Decide `llms.txt` and backlink updates manually. With user approval, follow normal `publish.ps1`, `git diff --check`, targeted staging and commit/push procedure. Use `--stage production` for local generated production HTML checks; this is not a live HTTP check. Verify the deployed site separately. Update docs at meaningful milestones, not automatically. A missing or unapproved hero blocks the image/article stages; use an approved collage rather than inventing different ingredients in a new hero.

Run synthetic smoke test: `python "$tools/test_smoke.py"`. Full live repo/build validation is required on the first real article.
