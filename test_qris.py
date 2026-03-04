import sys
import os

# Menambahkan directory saat ini ke sys.path agar bisa import qris
sys.path.append(os.getcwd())

from qris import calc_crc, convert_to_dynamic, parse_qris, build_qris

def test_qris_logic():
    # Contoh QRIS statis (sederhana untuk testing)
    # Tag 00: 01 (Payload Format Indicator)
    # Tag 01: 11 (Point of Initiation Method - Static)
    # Tag 63: 04 + CRC
    sample_static = "00020101021163046D30"
    
    print(f"Testing with: {sample_static}")
    
    dynamic_qris, err = convert_to_dynamic(sample_static, 25000)
    
    if err:
        print(f"FAILED: {err}")
        return
    
    print(f"Generated Dynamic QRIS: {dynamic_qris}")
    
    # Verifikasi Tag 01 berubah jadi 12
    tags = parse_qris(dynamic_qris)
    if tags.get("01") == "12":
        print("[PASS] Tag 01 is 12 (Dynamic)")
    else:
        print(f"[FAIL] Tag 01 is {tags.get('01')}, expected 12")
        
    # Verifikasi Tag 54 berisi nominal
    if tags.get("54") == "25000":
        print("[PASS] Tag 54 is 25000")
    else:
        print(f"[FAIL] Tag 54 is {tags.get('54')}, expected 25000")
        
    # Verifikasi CRC
    base_data = dynamic_qris[:-4]
    expected_crc = calc_crc(base_data)
    actual_crc = dynamic_qris[-4:]
    
    if expected_crc == actual_crc:
        print(f"[PASS] CRC is correct: {actual_crc}")
    else:
        print(f"[FAIL] CRC mismatch! Expected {expected_crc}, got {actual_crc}")

if __name__ == "__main__":
    test_qris_logic()
