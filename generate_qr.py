import qrcode

URL = "https://home.soerensen.de/service/servicewerkstaetten/"

img = qrcode.make(URL)
img.save("qr.png")

print("✅ QR-Code erstellt für Service-Werkstätten")