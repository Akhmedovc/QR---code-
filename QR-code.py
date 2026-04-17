import qrcode 

datafromuser = str(input("Введите данные для QR-кода: "))

data = datafromuser

img = qrcode.make(data)

img.save("qrcode.png")

print("QR-код успешно создан и сохранен как qrcode.png")

