"""Make web-sized WebP copies of the source photos into assets/media/.
Originals are never modified. Run: python tools/optimize_images.py"""
from pathlib import Path
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "media"
OUT.mkdir(parents=True, exist_ok=True)

# name -> (source, max long edge)
JOBS = {
    "hero":            ("assets/img/hero.jpg", 2000),
    "portrait":        ("Fichiers du site/Photo-officielle-carrée_vincent Fillion.png", 1200),
    "bio-wide":        ("assets/img/bio-full.jpg", 1800),
    "octocosme-1":     ("assets/img/octocosme-1.jpg", 2000),
    "octocosme-2":     ("assets/img/octocosme-2.jpg", 2000),
    "octocosme-3":     ("assets/img/octocosme-3.jpg", 1600),
    "octocosme-v1":    ("assets/img/octocosme-vernissage-1.jpg", 2000),
    "octocosme-v2":    ("assets/img/octocosme-vernissage-2.jpg", 1600),
    "octocosme-v3":    ("assets/img/octocosme-vernissage-3.jpg", 2000),
    "octocosme-s1":    ("assets/img/octocosme-still-1.png", 2000),
    "octocosme-s3":    ("assets/img/octocosme-still-3.png", 2000),
    "tumultes":        ("TUMULTES/113C2722.jpg", 2000),
    "tumultes-1":      ("assets/img/tumultes-1.jpg", 2000),
    "tumultes-2":      ("assets/img/tumultes-2.jpg", 2000),
    "tumultes-3":      ("assets/img/tumultes-3.jpg", 1600),
    "tumultes-4":      ("assets/img/tumultes-4.jpg", 2000),
    "tumultes-5":      ("TUMULTES/_MG_0020.jpg", 2000),
    "corollaire":      ("assets/img/corollaire.png", 1920),
    "corollaire-2":    ("assets/img/corollaire-2.png", 1920),
    "ensemble":        ("assets/img/ensemble-oscillateurs.jpg", 1600),
    "espoir":          ("Fichiers du site/IMG_3701.jpeg", 1800),
    "quebecoiseries":  ("assets/img/quebecoiseries.png", 250),
    # added 2026-11-29: live photo + images pulled from the 2026 press kit PDF
    "bio-live":        ("Fichiers du site/live-bw.jpg", 1400),
    "kamouropsie":     ("Fichiers du site/sat/s02-image5.jpg", 1400),   # photo: Léane Tremblay (SAT deck 2026)
    "ensemble-osc":    ("Fichiers du site/presse/p03-1.jpg", 1200),
    "ensemble-live":   ("Fichiers du site/presse/p11-1.jpg", 1800),
    "tumultes-visuel": ("Fichiers du site/presse/p02-0.jpg", 1600),
    "tumultes-boite":  ("TUMULTES/tumultes-boite.jpg", 1600),       # boîte à musique concrète, photo: Jonathan Goulet
    "cosmes":          ("Fichiers du site/cosmes.jpg", 1600),          # OCTOCOSM[E] panel + datacomposa, COSME[S] 2026
    "tumultes-6":      ("Fichiers du site/presse/p10-0.jpg", 1400),
    "octocosme-p1":    ("Fichiers du site/presse/p01-1.jpg", 1600),
    "octocosme-p2":    ("Fichiers du site/presse/p01-2.jpg", 1600),
}
ONLY = __import__("sys").argv[1:]

for name, (src, edge) in JOBS.items():
    if ONLY and name not in ONLY:
        continue
    p = ROOT / src
    if not p.exists():
        print("MISSING", src); continue
    im = ImageOps.exif_transpose(Image.open(p)).convert("RGB")
    im.thumbnail((edge, edge), Image.LANCZOS)
    dst = OUT / f"{name}.webp"
    im.save(dst, "WEBP", quality=78, method=6)
    # small thumb for lists / previews
    t = im.copy(); t.thumbnail((720, 720), Image.LANCZOS)
    t.save(OUT / f"{name}-sm.webp", "WEBP", quality=74, method=6)
    print(f"{name:16} {im.size}  {dst.stat().st_size//1024} KB")

for lang in ("f", "e"):
    for tone in ("black", "white"):
        s = ROOT / f"Fichiers du site/CCA_RGB_{tone}_{lang}.png"
        im = Image.open(s); im.thumbnail((900, 900), Image.LANCZOS)
        im.save(OUT / f"cca-{tone}-{'fr' if lang=='f' else 'en'}.png", optimize=True)
