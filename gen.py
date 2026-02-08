import qrcode
from qrcode.constants import ERROR_CORRECT_H

# 1. Define the input data (your website link)
DATA_TO_ENCODE = "https://verify.squarepharma.com.bd/"
OUTPUT_FILENAME = "squarepharma_qr_code.png"

# 2. Configure the QR Code parameters
# Using the QRCode class for greater control
qr = qrcode.QRCode(
    # Version: None lets the library choose the smallest appropriate size.
    version=None,
    
    # Error Correction: H (High, 30%) is recommended, especially if you plan to 
    # add a small logo in the center later, as it allows for more damage.
    error_correction=ERROR_CORRECT_H, 
    
    # Box Size: 10 pixels per module/square. Higher value means higher resolution image.
    box_size=10, 
    
    # Border: 4 modules (minimum standard requirement for scanning).
    border=4, 
)

# 3. Add the data and fit the matrix size
qr.add_data(DATA_TO_ENCODE)
qr.make(fit=True)

# 4. Create the final image object
# You can customize colors here.
img = qr.make_image(fill_color="black", back_color="white")

# 5. Save the image file
img.save(OUTPUT_FILENAME)

print(f"QR Code generated successfully for {DATA_TO_ENCODE}")
print(f"Saved as: {OUTPUT_FILENAME}")