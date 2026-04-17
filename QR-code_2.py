import qrcode 
import random

qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_L,
    box_size=10,
    border=4,
)

qr.add_data("https://youtube.com")
qr.make(fit=True)

img = qr.make_image(fill_color="black", back_color="white")

filename = f"qrcode_{random.randint(1, 1000)}.png"
img.save(filename)

print(f"QR-код успешно создан и сохранен как {filename}")
