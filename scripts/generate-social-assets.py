"""Generate deterministic social previews and icons from the original site photos."""
from pathlib import Path
from PIL import Image, ImageOps, ImageDraw, ImageFont

site = Path("/site")
assets = site / "assets"
logo = Image.open(assets / "image-01.jpg").convert("RGB")
hero = Image.open(assets / "image-02.jpg").convert("RGB")
navy = "#0a1c52"
red = "#e8261c"

# A square favicon uses the original red emblem and the first letter of the logo.
mark = logo.crop((0, 45, 234, 320))
icon = Image.new("RGB", (512, 512), "white")
mark = ImageOps.contain(mark, (448, 448), Image.Resampling.LANCZOS)
icon.paste(mark, ((512 - mark.width) // 2, (512 - mark.height) // 2))
icon.save(site / "favicon.ico", sizes=[(16,16), (32,32), (48,48)])
icon.resize((192,192), Image.Resampling.LANCZOS).save(assets / "icon-192.png")
icon.resize((180,180), Image.Resampling.LANCZOS).save(site / "apple-touch-icon.png")

# Open Graph JPEG, 1200x630: original logo and real installation photograph.
share = Image.new("RGB", (1200,630), navy)
photo = ImageOps.fit(hero, (475,630), Image.Resampling.LANCZOS, centering=(0.5,0.42))
share.paste(photo, (725,0))
draw = ImageDraw.Draw(share)
draw.rectangle((714,0,724,629), fill=red)
draw.rounded_rectangle((48,52,673,319), radius=22, fill="white")
brand = ImageOps.contain(logo, (578,235), Image.Resampling.LANCZOS)
share.paste(brand, (48+(625-brand.width)//2, 52+(267-brand.height)//2))
font_dir = Path("/usr/share/fonts/ttf-dejavu")
if not font_dir.exists():
    font_dir = Path("/usr/share/fonts/truetype/dejavu")
bold = str(font_dir / "DejaVuSans-Bold.ttf")
regular = str(font_dir / "DejaVuSans.ttf")
draw.text((48,350), "SONIDO AUTOMOTIVO", font=ImageFont.truetype(bold,42), fill="white")
draw.rectangle((48,421,160,429), fill=red)
draw.text((48,452), "Rivera, Uruguay", font=ImageFont.truetype(bold,35), fill="white")
draw.text((48,512), "Audio  •  LED  •  Instalaciones", font=ImageFont.truetype(regular,27), fill="#d7ddf2")
share.save(assets / "social-share.jpg", quality=88, optimize=True, progressive=False)
