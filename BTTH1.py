
inventory_stock = 100 
total_revenue = 0.0

menu ="""========== TECHSTORE MANAGEMENT SYSTEM ==========
    1. Nhập thêm hàng vào kho
    2. Bán hàng (Tính toán hóa đơn)
    3. Xem báo cáo tổng quan
    4. Thoát chương trình
    =================================================
    """    

def  add_stock(amount):
    global inventory_stock
    print(f"Đã nhập thành công {amount} vào kho")
    inventory_stock += amount
    print(f"Tồn kho hiện tại:{inventory_stock}")

def process_sale(quantity):
    global inventory_stock
    if quantity > inventory_stock:
        print("Lỗi: Số lượng hàng không đủ")
    else:
        return 0
    
def canculate_final_price (quantity,price):
    global inventory_stock,total_revenue
    discount = 0
    total_temp = quantity * price
    if total_temp >= 1000:
        discount = total_temp *0.1
        vat = (total_temp -discount)*0.08
    final_total =total_temp - discount +vat
    inventory_stock -= quantity
    total_revenue += final_total
    bill = f"""
-> Hóa đơn chi tiết:
Số lượng: {quantity} | Đơn giá: ${price}
Tạm tính: ${total_temp}
Giảm giá (10%): ${discount}
Thuế VAT (8%): ${vat}
Tổng thanh toán: ${final_total}
Đã bán thành công!
"""
    print(bill)

def print_report():
    global inventory_stock, total_revenue
    report = f"""
--- BÁO CÁO KINH DOANH ---
Tồn kho hiện tại: {inventory_stock} sản phẩm
Tổng doanh thu: ${total_revenue}
"""
    print(report)


try:
    while True:
        print(menu)
        select = int(input("Chọn chức năng(1-4): "))

        if select == 1:
            print("---- Nhập hàng ----")
            while True:
                amount = input("Nhập số lượng hàng muốn thêm: ")
                if (amount.isdigit()):
                    amount = int(amount)
                    break
                else:
                    print("Nhập dữ liệu không hợp lệ")
            add_stock(amount)
        elif select == 2:
            print(" --- Bán hàng ---")
            while True:
                quantity = input("Nhập số lượng hàng muốn mua: ")
                if (amount.isdigit()):
                    quantity = int(quantity)
                    break
                else:
                    print("Nhập dữ liệu không hợp lệ")
            print(" --- Bán hàng ---")
            while True:
                price = input("Nhập đơn giá: ")
                if (amount.isdigit()):
                    price = int(price)
                    break
                else:
                    print("Nhập dữ liệu không hợp lệ")
            if process_sale(quantity) == 0:
                canculate_final_price(quantity,price)
        elif select == 3:
            print_report()
        elif select == 4:
            print("Đã thoát khỏi chương trình ")
            break
        else:
            print("Nhập sai ,vui lòng nhập lại !")
except ValueError:
    print("Bạn cần nhập số .Yêu cầu nhập lại")
        