import pandas as pd 
import sqlite3 
import os 
 
def run_etl(): 
    print(" STARTED ETL PROCESS...") 
 
    # --- PHASE 1: EXTRACT (Trích xuất) --- 
    print("[1] Extracting data from heterogeneous sources...") 
     
    # Nguồn 1: Đọc file CSV 
    try: 
        df_customers = pd.read_csv('customers.csv') 
        print(f"   -> Loaded {len(df_customers)} customers from CSV.") 
    except Exception as e: 
        print(f"Error reading CSV: {e}") 
        return 
 
    # Nguồn 2: Đọc SQL Database 
    try: 
        conn = sqlite3.connect('orders.db') 
        df_orders = pd.read_sql_query("SELECT * FROM orders", conn) 
        print(f"   -> Loaded {len(df_orders)} orders from SQLite.") 
    except Exception as e: 
        print(f"Error reading DB: {e}") 
        return 
    finally: 
        if conn: conn.close() 
 
    # --- PHASE 2: TRANSFORM (Xử lý & Gộp) --- 
    print("[2] Transforming data...") 
 
    # Bước 2.1: Join 2 bảng lại với nhau dựa trên ID 
    # (Tương tự VLOOKUP trong Excel hoặc JOIN trong SQL) 
    merged_df = pd.merge(df_orders, df_customers, left_on='customer_id', 
right_on='id', how='left') 
 
    # Bước 2.2: Tính tổng tiền chi tiêu theo từng khách 
    report_df = merged_df.groupby(['name', 
'email'])['amount'].sum().reset_index() 
     
    # Bước 2.3: Đổi tên cột cho đẹp 
    report_df.columns = ['Customer Name', 'Email', 'Total Spent'] 
    # lọc khách hàng có total spent > 500
    report_df = report_df[report_df['Total Spent'] > 500]
    # sắp xếp theo total spent giảm dần
    report_df = report_df.sort_values(by='Total Spent', ascending=False)
    # --- PHASE 3: LOAD (Tải ra báo cáo) --- 
    print("[3] Loading Data to Report...") 
    print("\n--- FINAL REPORT ---") 
    print(report_df) 
     
    # Xuất ra file kết quả 
    report_df.to_csv('final_report.csv', index=False) 
print("\n Report saved to 'final_report.csv'") 
if __name__ == "__main__": 
# Kiểm tra xem DB có tồn tại chưa, nếu chưa thì tạo (cho trường hợp chạy Docker lần đầu) 
    if not os.path.exists('orders.db'): 
        import init_db # Tự động chạy script tạo DB nếu chưa có 
    run_etl() 