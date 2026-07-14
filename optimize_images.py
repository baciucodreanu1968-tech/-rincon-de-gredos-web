import os
from PIL import Image

SRC = "Imagenes"
OUT = "assets/img"

# (filename, max_width, quality)
JOBS = [
    ("entorno.png", 1920, 72),
    ("hotel.png", 1400, 75),
    ("habitacion_01.png", 1000, 75),
    ("habitacion_02.png", 1000, 75),
    ("habitacion_03.png", 1000, 75),
    ("paisaje.png", 1600, 72),
]

os.makedirs(OUT, exist_ok=True)

for filename, max_w, quality in JOBS:
    src_path = os.path.join(SRC, filename)
    name = os.path.splitext(filename)[0]
    out_path = os.path.join(OUT, f"{name}.webp")

    with Image.open(src_path) as img:
        img = img.convert("RGB")
        w, h = img.size
        if w > max_w:
            new_h = int(h * (max_w / w))
            img = img.resize((max_w, new_h), Image.LANCZOS)
        img.save(out_path, "WEBP", quality=quality, method=6)

    src_size = os.path.getsize(src_path) / 1024 / 1024
    out_size = os.path.getsize(out_path) / 1024
    print(f"{filename}: {src_size:.1f}MB -> {name}.webp: {out_size:.0f}KB")
