import qrcode 

unidata = {
    "Python - программирование": "9:00-10:20",
    "Кибербезопасность": "10:30-11:50",
    "Основы ИИ": "12:00-13:20"
}

data = "\n".join(f"{k}: {v}" for k, v in unidata.items())

img = qrcode.make(data)

img.save("qrcode.png")

print("QR-код успешно создан и сохранен как qrcode.png")

