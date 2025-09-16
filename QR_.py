import qrcode as qr

img = qr.make("https://www.youtube.com/shorts/SE5lzfLcY1A")

img.save("CLICK NOW AND ENJOY.png")