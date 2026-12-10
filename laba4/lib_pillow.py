from PIL import Image, ImageDraw

def demo_pillow():
    image = Image.new("RGB", (320, 120), "white")
    draw = ImageDraw.Draw(image)
    draw.rectangle((10, 10, 310, 110), outline="navy", width=3)
    draw.text((35, 50), "Python + Pillow", fill="black")
    image.save("lab4_pillow.png")
    print("Зображення збережено у lab4_pillow.png")
