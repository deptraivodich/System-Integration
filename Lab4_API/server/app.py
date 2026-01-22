from flask import Flask, request, jsonify 
import json
import os


app = Flask(__name__)

DATA_DIR = "data" 
DATA_FILE = os.path.join(DATA_DIR, "orders.json")

# Đảm bảo thư mục data tồn tại
if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

# Load dữ liệu từ file khi server khởi động
def load_orders():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

# Lưu dữ liệu vào file
def save_orders(orders):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(orders, f, indent=2)

orders = load_orders() 
 
@app.route('/orders', methods=['POST']) 
def create_order(): 
    # 1. Nhận dữ liệu JSON từ Client gửi lên 
    data = request.get_json() 
     
    # 2. Validate đơn giản 
    if not data or 'product' not in data or 'amount' not in data: 
        return jsonify({"error": "Invalid Data"}), 400 
     
    # 3. Lưu vào "Database" 
    new_order = { 
        "id": len(orders) + 1, 
        "product": data['product'], 
        "amount": data['amount'], 
        "status": "CONFIRMED" 
    } 
    orders.append(new_order) 
    save_orders(orders) # thêm ở đây
     
    print(f"Received Order: {new_order}") 
    return jsonify(new_order), 201 
 
@app.route('/orders', methods=['GET']) 
def get_orders(): 
    return jsonify({"total": len(orders), "data": orders}) 
 
if __name__ == '__main__': 
    app.run(host='0.0.0.0', port=5000)