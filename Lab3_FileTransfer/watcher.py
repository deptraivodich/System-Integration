import os 
import time 
import shutil 
import csv 
 
# Cấu hình đường dẫn (Path) 
INPUT_DIR = './input' 
PROCESSED_DIR = './processed' 
ERROR_DIR = './error' 
 
def process_file(filepath): 
    print(f"⚡ Found new file: {filepath}") 
    filename = os.path.basename(filepath) 

    with open(filepath, 'r') as f: 
        reader = csv.DictReader(f) 
        print("   --- READING DATA ---")
     
        for row in reader: 
            try: 
                sku = row['sku'] 
                qty = int(row['qty']) # Có thể gây lỗi nếu qty không phải số 
                 
                # Validation Logic (Kiểm tra dữ liệu bẩn) 
                if qty < 0: 
                    raise ValueError(f"Stock cannot be negative: {qty}") 
                 
                print(f"   > Updated SKU: {sku} | New Qty: {qty}") 

            except Exception as e: 
                print(f"⚠️ Skipped bad row {row} | Reason: {e}") 
                continue  # bỏ dòng lỗi, xử lý tiếp dòng sau

    # Nếu đọc xong xuôi không lỗi -> Move sang folder Processed 
    shutil.move(filepath, os.path.join(PROCESSED_DIR, filename)) 
    print(f"✅ Success! Moved to {PROCESSED_DIR}")
 
def start_watching(): 
    print("👀 Watchdog Service Started... Waiting for files in /input") 
    while True: 
        # 1. Quét tất cả file trong thư mục Input 
        files = os.listdir(INPUT_DIR) 
         
        if files: 
            for file in files: 
                if file.endswith('.csv'): 
                    # 2. Tạo đường dẫn đầy đủ và xử lý 
                    full_path = os.path.join(INPUT_DIR, file) 
                    process_file(full_path) 
         
        # 3. Ngủ 5 giây rồi quét tiếp (Cơ chế Polling) 
        time.sleep(5) 
 
if __name__ == "__main__": start_watching()