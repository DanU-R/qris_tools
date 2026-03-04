import cv2
import numpy as np
import qrcode
import os

def calc_crc(data):
    """Menghitung CRC-16/CCITT-FALSE sesuai standar EMVCo/QRIS"""
    crc = 0xFFFF
    for i in range(len(data)):
        crc ^= ord(data[i]) << 8
        for j in range(8):
            if crc & 0x8000:
                crc = (crc << 1) ^ 0x1021
            else:
                crc <<= 1
    return hex(crc & 0xFFFF).upper()[2:].zfill(4)

def parse_qris(qris_content):
    """Memparsed data QRIS menjadi dictionary {tag: value}"""
    tags = {}
    i = 0
    while i < len(qris_content) - 4:  # Abaikan 6304 + CRC di akhir
        tag = qris_content[i:i+2]
        length = int(qris_content[i+2:i+4])
        value = qris_content[i+4:i+4+length]
        tags[tag] = value
        i += 4 + length
    return tags

def build_qris(tags):
    """Menyusun kembali string QRIS dari dictionary tags, lalu hitung CRC"""
    # Urutkan tag secara ascending sesuai standar EMVCo
    sorted_keys = sorted(tags.keys())
    res = ""
    for k in sorted_keys:
        if k == "63": continue # CRC dihitung di akhir
        val = tags[k]
        res += f"{k}{len(val):02d}{val}"
    
    res += "6304"
    crc = calc_crc(res)
    return res + crc

def convert_to_dynamic(qris_static, nominal):
    """Mengubah QRIS statis menjadi dinamis dengan nominal tertentu"""
    try:
        if "6304" not in qris_static:
            return None, "Error: Format QRIS tidak valid"
        
        tags = parse_qris(qris_static)
        
        # 1. Update Tag 01 (Point of Initiation Method)
        # 11 = Static, 12 = Dynamic
        tags["01"] = "12"
        
        # 2. Update/Add Tag 54 (Transaction Amount)
        tags["54"] = str(nominal)
        
        # 3. Build string baru
        dynamic_qris = build_qris(tags)
        return dynamic_qris, None
    except Exception as e:
        return None, f"Error: {str(e)}"

def process_qris_image(image_path, amount):
    if not os.path.exists(image_path):
        print(f"[-] File tidak ditemukan: {image_path}")
        return
    
    # Membaca gambar menggunakan OpenCV
    img = cv2.imread(image_path)
    detector = cv2.QRCodeDetector()
    
    # Mendeteksi dan mendecode QR code
    data, bbox, straight_qrcode = detector.detectAndDecode(img)
    
    if data:
        print(f"[+] QRIS Asli Terdeteksi: {data[:50]}...")
        dynamic_qris, err = convert_to_dynamic(data, amount)
        
        if err:
            print(f"[-] {err}")
            return
            
        print(f"[+] QRIS Dinamis Berhasil Dibuat (Nominal: {amount})")
        print(f"--- DATA QRIS ---\n{dynamic_qris}\n-----------------")
        
        # Generate gambar QR baru
        img_new = qrcode.make(dynamic_qris)
        output_name = "qris_dynamic_generated.png"
        img_new.save(output_name)
        print(f"[+] Gambar QRIS baru disimpan ke: {output_name}")
        
        return dynamic_qris
    else:
        print("[-] Gagal mendeteksi QR Code dari gambar.")
        return None

if __name__ == "__main__":
    # --- CARA PAKAI ---
    # Ganti 'qris_merchant.jpg' dengan file hasil upload Anda
    # Ganti 15000 dengan nominal yang diinginkan
    process_qris_image('qris_merchant.jpg', 1000)
