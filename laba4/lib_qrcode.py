import qrcode

def demo_qrcode():
    qrcode.make("Лабораторна робота №4").save("lab4_qr.png")
    print("QR-код збережено у lab4_qr.png")
