import qrcode

print("Goretskiy David, IT-31")

text = "Goretskiy David, IT-31, goretskiy.david@gmail.com.ua"

image = qrcode.make(text)
image.save("contact.png")

print("saved: contact.png")
