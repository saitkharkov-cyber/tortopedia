"""Create responsive WebP files from approved sources; dry run by default."""
from PIL import Image, ImageOps
from common import arguments, manifest, asset_dir, image_variants, asset_name, safe_run
import io


def main():
    p = arguments(__doc__)
    p.add_argument('--apply', action='store_true')
    p.add_argument('--quality', type=int, default=85)
    args = p.parse_args()
    if not 1 <= args.quality <= 100:
        raise ValueError('Quality must be 1–100')
    root, folder, m = manifest(args)
    dest = asset_dir(root, m)
    planned = {}
    for v in m['images']:
        with Image.open(folder / v['source']) as raw:
            im = ImageOps.exif_transpose(raw).convert('RGB')
        w, h = im.size
        for width in image_variants(w):
            height = round(h * width / w)
            f = dest / asset_name(v['name'], width, w)
            buf = io.BytesIO()
            im.resize((width, height), Image.Resampling.LANCZOS).save(buf, 'WEBP', quality=args.quality, method=6)
            data = buf.getvalue()
            if f.exists() and f.read_bytes() != data:
                raise ValueError(f'Refusing to overwrite different asset: {f}')
            planned[f] = data
            print(f'{f.relative_to(root)}: {width}x{height}; {len(data):,} bytes')
    if args.apply:
        dest.mkdir(parents=True, exist_ok=True)
        for f, data in planned.items():
            if not f.exists():
                with f.open('xb') as handle:
                    handle.write(data)
    print('APPLIED' if args.apply else 'DRY RUN: no files written')


if __name__ == '__main__':
    safe_run(main)
