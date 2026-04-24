import qrcode
from PIL import Image, ImageDraw

# WICHTIG: Für die Redirect-Lösung muss hier die GitHub-Pages-URL rein
DATA = "https://soerensenadmin.github.io/pruefblatt/"   # <- ggf. deine Pages-URL
LOGO_PATH = "logo.png"
OUT_FILE = "qr_logo.png"

# 1) QR mit hoher Fehlerkorrektur erzeugen (wichtig fürs Logo)
qr = qrcode.QRCode(
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=10,
    border=4
)
qr.add_data(DATA)
qr.make(fit=True)

qr_img = qr.make_image(fill_color="black", back_color="white").convert("RGBA")

# 2) Logo laden und auf sinnvolle Größe skalieren
logo = Image.open(LOGO_PATH).convert("RGBA")
qr_w, qr_h = qr_img.size

# ~20–25% der QR-Breite ist in der Praxis sehr scan-sicher
target_logo_w = int(qr_w * 0.22)
ratio = target_logo_w / logo.size[0]
target_logo_h = int(logo.size[1] * ratio)
logo = logo.resize((target_logo_w, target_logo_h), Image.Resampling.LANCZOS)

# 3) Weißes Badge hinter das Logo (macht Scans zuverlässiger)
padding = int(qr_w * 0.02)
badge_w = logo.size[0] + 2 * padding
badge_h = logo.size[1] + 2 * padding

badge = Image.new("RGBA", (badge_w, badge_h), (255, 255, 255, 255))

# optional: abgerundete Ecken fürs Badge
mask = Image.new("L", (badge_w, badge_h), 0)
draw = ImageDraw.Draw(mask)
radius = int(min(badge_w, badge_h) * 0.15)
draw.rounded_rectangle((0, 0, badge_w, badge_h), radius=radius, fill=255)
badge.putalpha(mask)

badge.paste(logo, (padding, padding), logo)

# 4) Badge mittig platzieren
pos = ((qr_w - badge_w) // 2, (qr_h - badge_h) // 2)
qr_img.paste(badge, pos, badge)

# 5) Speichern
qr_img.save(OUT_FILE)
print("✅ QR mit Logo erstellt:", OUT_FILE)