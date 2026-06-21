import qrcode

image = qrcode.make("Wow!!! You are a coder now...")
image.save("qr.png")

print("QR code generated")
