"""Optimiza las fotos de images/talleres/<regional>/ y las inserta en el carrusel de index.qmd.

Uso:  python3 scripts/fotos.py            (todas las regionales con fotos)
Las fotos originales no se tocan; las versiones web van a images/talleres/web/<regional>/.
Orden en el carrusel: numérico/alfabético por nombre de archivo.
"""
import re, pathlib
from PIL import Image, ImageOps

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC, WEB = ROOT / "images/talleres", ROOT / "images/talleres/web"
EXT = {".jpg", ".jpeg", ".png", ".webp", ".heic"}
key = lambda p: [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", p.stem)]

qmd = (ROOT / "index.qmd").read_text()
for d in sorted(p for p in SRC.iterdir() if p.is_dir() and p.name != "web"):
    fotos = sorted((f for f in d.iterdir() if f.suffix.lower() in EXT), key=key)
    if not fotos:
        continue
    out = WEB / d.name; out.mkdir(parents=True, exist_ok=True)
    for old in out.glob("*.jpg"): old.unlink()          # regenerado a partir de los originales
    figs = []
    for i, f in enumerate(fotos, 1):
        im = ImageOps.exif_transpose(Image.open(f)).convert("RGB")
        im.thumbnail((1600, 1600))
        name = f"{i:02d}.jpg"; im.save(out / name, quality=80, optimize=True, progressive=True)
        figs.append(f'<figure class="photo{" is-active" if i == 1 else ""}"><img src="images/talleres/web/{d.name}/{name}" alt="Taller regional, foto {i}" loading="lazy"></figure>')
    inner = "\n          ".join(figs)
    pat = re.compile(r'(<div class="region-panel[^>]*id="panel-' + d.name + r'".*?<div class="photo-carousel">\s*)<div class="region-photo.*?</div>(\s*<!--)', re.S)
    qmd, n = pat.subn(lambda m: m.group(1) + f'<div class="region-photo">\n          {inner}\n        </div>' + m.group(2), qmd)
    print(f"{d.name}: {len(fotos)} fotos", "OK" if n else "(panel no encontrado)")
(ROOT / "index.qmd").write_text(qmd)
