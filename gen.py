import qrcode
from qrcode.constants import ERROR_CORRECT_H

# 1. Take data input from console
DATA_TO_ENCODE = input("Enter the data to encode in the QR Code: ")
OUTPUT_FILENAME = input("Enter the output filename (e.g., 'qrcode.png'): ")

# 2. Configure the QR Code parameters
# Using the QRCode class for greater control
qr = qrcode.QRCode(
    # Version: None lets the library choose the smallest appropriate size.
    version=None,
    
    # Error Correction: H (High, 30%)
    error_correction=ERROR_CORRECT_H, 
    
    # Box Size: 10 pixels per module/square
    box_size=10, 
    
    # Border: 4 modules 
    border=4, 
)

# 3. Add the data and fit the matrix size
qr.add_data(DATA_TO_ENCODE)
qr.make(fit=True)

# 4. Create the final image object
img = qr.make_image(fill_color="black", back_color="white")

# 5. Save the image file
img.save(OUTPUT_FILENAME)

print(f"QR Code generated successfully for {DATA_TO_ENCODE}")
print(f"Saved as: {OUTPUT_FILENAME}")