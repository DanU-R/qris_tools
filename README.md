# QRIS Tools

A Python-based utility to convert static QRIS to dynamic QRIS with a specific amount.

## Features

- **Static to Dynamic Conversion**: Easily inject a transaction amount into a static QRIS code.
- **CRC-16/CCITT-FALSE Calculation**: Accurate CRC calculation according to EMVCo/QRIS standards.
- **QR Code Detection**: Detect and decode QR codes from images.
- **QR Code Generation**: Generate a new QR code image with the dynamic QRIS payload.

## Requirements

- Python 3.x
- OpenCV (`opencv-python`)
- NumPy
- qrcode

## Installation

```bash
pip install opencv-python numpy qrcode[pil]
```

## Usage

1. Place your merchant QRIS image (e.g., `qris_merchant.jpg`) in the project directory.
2. Update the filename and amount in `qris.py`:

```python
if __name__ == "__main__":
    process_qris_image('qris_merchant.jpg', 15000)
```

3. Run the script:

```bash
python qris.py
```

4. The generated dynamic QRIS will be saved as `qris_dynamic_generated.png`.

## Test

Run the test script to verify functionality:

```bash
python test_qris.py
```
