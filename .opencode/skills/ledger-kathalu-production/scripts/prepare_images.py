import os
from PIL import Image, ImageDraw, ImageEnhance, ImageOps

SRC = os.path.expanduser(r"~\Downloads")
DST = r"C:\Users\likhil\Documents\business-lekka\episodes\001-nirma-trailer\assets\images"
os.makedirs(DST, exist_ok=True)

mapping = [
    ("jpeg.jpg", "01-1969-bicycle.jpg"),
    ("jpeg (1).jpg", "02-packing-powder.jpg"),
    ("Designer.png", "03-clothesline.jpg"),
    ("Designer (1).png", "04-shelf-war.jpg"),
    ("Designer (2).png", "05-india-map.jpg"),
    ("Designer (3).png", "06-empty-shelf.jpg"),
    ("Designer (4).png", "07-founder-ledger.jpg"),
    ("Designer (5).png", "08-end-card.jpg"),
]


def fit_9x16(im, centering=(0.5, 0.5)):
    return ImageOps.fit(im.convert("RGB"), (1080, 1920), method=Image.LANCZOS, centering=centering)


for src_name, dst_name in mapping:
    path = os.path.join(SRC, src_name)
    im = Image.open(path)
    out = fit_9x16(im)
    out.save(os.path.join(DST, dst_name), quality=92, subsampling=1)
    print("wrote", dst_name, out.size)


