# Generate QR Code

A simple Python utility to generate QR codes from text input and save them as image files.

## Features

- **Easy-to-use CLI**: Interactive command-line interface for data input
- **High Error Correction**: Built-in high error correction (30%) for reliable scanning
- **Customizable Parameters**: Configurable box size and border settings
- **Flexible Output**: Saves QR codes as PNG images with custom filenames
- **Auto-sizing**: Automatically determines the optimal QR code size based on data length

## Requirements

- Python 3.x
- `qrcode` library
- `Pillow` (PIL) library for image handling

## Installation

1. Clone or download this repository
2. Install the required dependencies:
   ```bash
   pip install qrcode[pil]
   ```

## Usage

Run the script from the command line:

```bash
python gen.py
```

The script will prompt you for:
1. **Data to encode**: Enter the text or URL you want to encode in the QR code
2. **Output filename**: Specify where to save the generated QR code (e.g., `qrcode.png`)

### Example

```
Enter the data to encode in the QR Code: https://github.com
Enter the output filename (e.g., 'qrcode.png'): my_qr_code.png
QR Code generated successfully for https://github.com
Saved as: my_qr_code.png
```

## Configuration

The QR code is configured with the following parameters:

- **Version**: Auto (automatically chooses the smallest appropriate size)
- **Error Correction Level**: H (High - 30% error recovery capability)
- **Box Size**: 10 pixels per module
- **Border**: 4 modules thick
- **Fill Color**: Black
- **Background Color**: White

## License

See the LICENSE file for details.