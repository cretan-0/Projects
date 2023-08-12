# converting text/link to QR Code

# install all the libraries needed
# create a function that collects a text and converts it to a QR Code
# save the QR Code as an image
# run the function

# run on cmd:
# windows: pip install qrcode image
# linux/macOS: pip3 install qrcode image


import qrcode
def generate_qrcode(text):

    qr = qrcode.QRCode(
        version = 1,
        error_correction = qrcode.constants.ERROR_CORRECT_L,
        box_size = 10,
        border = 4
    )

    qr.add_data(text)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", black_color="white")
    img.save("qrimg.png")

generate_qrcode("https://github.com/cretan-0/Algo/tree/main")
