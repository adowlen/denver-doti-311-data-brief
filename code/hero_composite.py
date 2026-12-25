# Hero: generated illustration (hero_source/*.webp) with headline composited over a dark scrim band at top via Pillow.
import os, glob
from PIL import Image, ImageDraw, ImageFont
PKG=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src=sorted(glob.glob(PKG+"/hero_source/*.webp"))[0]
art=Image.open(src).convert("RGB")
W,H=1600,1000
art=art.resize((W,H))
# darken top band for scrim legibility
overlay=Image.new("RGB",(W,300),(24,24,24))
art.paste(overlay,(0,0))
d=ImageDraw.Draw(art)
d.rectangle([0,296,W,300], fill=(245,158,11))
def font(sz,bold=True):
    p="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    try: return ImageFont.truetype(p,sz)
    except Exception: return ImageFont.load_default()
d.text((56,42),"42 days vs 2 days",font=font(84),fill=(245,158,11))
d.text((56,150),"Transportation Design median 42.0 days; Street Maintenance 2.0 days",font=font(36),fill=(245,245,245))
d.text((56,215),"Source: Denver Open Data Catalog, DOTI 311 Service Request Calls (layer 2), pulled 2026-12-25",font=font(25,bold=False),fill=(170,215,210))
d.text((56,930),"Machine Readable - Denver DOTI 311, 2026-12-25",font=font(26,bold=False),fill=(245,245,245))
art.save(PKG+"/hero.png")
print(art.size, src)
