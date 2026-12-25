"""Word fayldagi rasmlarni 15,5 sm kenglik uchun 300 dpi (1900 px) gacha kichraytiradi.
Ishlatish: python3 scripts/79_docx_siqish.py kirish.docx chiqish.docx"""
import sys, zipfile, io
from PIL import Image
src, dst = sys.argv[1], sys.argv[2]
with zipfile.ZipFile(src) as zi, zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED) as zo:
    for it in zi.infolist():
        data = zi.read(it.filename)
        if it.filename.startswith('word/media/') and it.filename.lower().endswith(('.png', '.jpg', '.jpeg')):
            im = Image.open(io.BytesIO(data))
            if max(im.size) > 1900:
                im.thumbnail((1900, 1900), Image.LANCZOS)
            b = io.BytesIO()
            if it.filename.lower().endswith('.png'):
                if im.mode not in ('RGB', 'RGBA', 'L', 'P'): im = im.convert('RGBA')
                im = im.convert('RGBA').quantize(256, method=Image.FASTOCTREE, dither=Image.NONE) if im.mode in ('RGB', 'RGBA') else im
                im.save(b, 'PNG', optimize=True)
            else:
                im.convert('RGB').save(b, 'JPEG', quality=88, optimize=True)
            if len(b.getvalue()) < len(data): data = b.getvalue()
        zo.writestr(it, data)
