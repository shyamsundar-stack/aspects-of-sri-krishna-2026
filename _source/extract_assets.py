"""Lift the artwork out of the invitation PDF (nothing is redrawn).
    pip install pymupdf pillow
    python _source/extract_assets.py "path/to/Aspects of Sri Krishna 2026.pdf"
Then run make_cards.py, which builds the share cards from the page."""
import io, sys
from pathlib import Path
import pymupdf
from PIL import Image, ImageDraw, ImageOps
IMG = Path(__file__).resolve().parent.parent / 'assets' / 'img'
doc = pymupdf.open(sys.argv[1]); page = doc[0]

def xref(x):
    base = pymupdf.Pixmap(doc, x); mask = next(i[1] for i in page.get_images(full=True) if i[0] == x)
    if base.colorspace.n > 3: base = pymupdf.Pixmap(pymupdf.csRGB, base)
    return Image.open(io.BytesIO(pymupdf.Pixmap(base, pymupdf.Pixmap(doc, mask)).tobytes('png'))).convert('RGBA')
def trim(im): return im.crop(im.getchannel('A').point(lambda a: 255 if a > 8 else 0).getbbox())
def webp(im, name, q=84):
    im.save(IMG / f'{name}.webp', 'WEBP', quality=q, method=6); print(name, im.size, (IMG / f'{name}.webp').stat().st_size // 1024, 'KB')

z = 900 / page.rect.width
cover = Image.open(io.BytesIO(page.get_pixmap(matrix=pymupdf.Matrix(z, z)).tobytes('png'))).convert('RGB')
cover.save(IMG / 'posters/cover.jpg', quality=84, optimize=True, progressive=True); webp(cover, 'posters/cover', 80)

art = trim(xref(145)); webp(art, 'vasudeva', 86)
waves = xref(137); sky = Image.new('RGBA', waves.size, (30, 40, 49, 255)); sky.alpha_composite(waves); webp(sky.convert('RGB'), 'waves', 82)

# The three gurus. On the cover the title sits between them; here the right-hand
# pair moves in by 72 pt so they stand together.
order = [i['xref'] for i in page.get_image_info(xrefs=True) if i['xref'] in (143, 144, 146)]
rects = {x: page.get_image_rects(x)[0] for x in order}; S = 4.2
c = Image.new('RGBA', (round(298 * S), round(160 * S)))
for x in order:
    r = rects[x]; im = xref(x).resize((round(r.width * S), round(r.height * S)), Image.LANCZOS)
    big = Image.new('RGBA', c.size); dx = 0 if x == 146 else -72
    big.paste(im, (round((r.x0 + dx) * S), round((r.y0 - 240) * S))); c.alpha_composite(big)
webp(trim(c), 'gurus', 84)

# The printed title, on its own, in ivory for the dark hero.
for x in {i[0] for i in page.get_images()}: page.delete_image(x)
Z = 12; clip = pymupdf.Rect(80, 236, 216, 310)
g = Image.open(io.BytesIO(page.get_pixmap(matrix=pymupdf.Matrix(Z, Z), clip=clip).tobytes('png'))).convert('L')
wm = Image.new('RGBA', g.size, (255, 248, 236, 0)); wm.putalpha(ImageOps.invert(g))
wm = trim(wm); wm.thumbnail((1000, 1000), Image.LANCZOS); webp(wm, 'wordmark', 90)

f = Image.new('RGBA', (192, 192)); ImageDraw.Draw(f).rounded_rectangle((0, 0, 191, 191), 40, fill=(12, 42, 53, 255))
k = art.resize((172, round(172 * art.height / art.width)), Image.LANCZOS); f.alpha_composite(k, (10, (192 - k.height) // 2)); f.save(IMG / 'favicon.png', optimize=True)
