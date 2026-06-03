inventory_stock = 100
total_revenue = 0.0

def add_stock(amount):
    global inventory_stock

    if amount <= 0:
        print("Dữ liệu nhập vào phải lớn hơn 0")
        return

    inventory_stock += amount
    print(f"Đã nhập thành công {amount} sản phẩm.")
    print(f"Tồn kho hiện tại: {inventory_stock}")


def process_sale(quantity):
    if quantity <= 0:
        print("Dữ liệu nhập vào phải lớn hơn 0")
        return False

    if quantity > inventory_stock:
        print(
            f"Lỗi: Không đủ hàng trong kho. Tồn kho hiện tại chỉ còn {inventory_stock}"
        )
        return False

    return True


def so_tien(quantity, price):
    subtotal = quantity * price

    discount = 0

    if subtotal >= 1000:
        discount = subtotal * 0.1

    after_discount = subtotal - discount
    vat = after_discount * 0.08
    final_total = after_discount + vat

    return subtotal, discount, vat, final_total


def sell_product(quantity, price):
    global inventory_stock
    global total_revenue

    if price <= 0:
        print("Dữ liệu nhập vào phải lớn hơn 0.")
        return

    if not process_sale(quantity):
        return

    subtotal, discount, vat, final_total = so_tien(
        quantity, price
    )

    inventory_stock -= quantity
    total_revenue += final_total

    print("-> Hóa đơn chi tiết:")
    print(f"Số lượng: {quantity} | Đơn giá: ${price}")
    print(f"Tạm tính: ${subtotal}")
    print(f"Giảm giá (10%): ${discount}")
    print(f"Thuế VAT (8%): ${vat}")
    print(f"Tổng thanh toán: ${final_total}")
    print("Đã bán thành công!")


def print_report():
    print("--- BÁO CÁO KINH DOANH ---")
    print(f"Tồn kho hiện tại: {inventory_stock} sản phẩm")
    print(f"Tổng doanh thu: ${total_revenue}")


while True:
    choice = input("""
========== TECHSTORE MANAGEMENT SYSTEM ==========
1. Nhập thêm hàng vào kho
2. Bán hàng (Tính toán hóa đơn)
3. Xem báo cáo tổng quan
4. Thoát chương trình
=================================================
Chọn chức năng (1-4): 
""")
    match choice:
        case "1":
            print("--- NHẬP HÀNG ---")
            amount = input("Nhập số lượng sản phẩm muốn thêm: ")
            if not amount.isdigit():
                print("Lỗi, nhập lại")
                continue

            add_stock(int(amount))

        case "2":
            print("--- BÁN HÀNG ---")
            quantity = int(input("Nhập số lượng mua: "))
            price = float(input("Nhập đơn giá ($): "))

            if not quantity.isdigit() or not price.isdigit():
                print("Lỗi, nhập lại")
                continue

            sell_product (quantity, price)

        case "3":
            print_report()

        case "4":
            print("Lưu dữ liệu và thoát chương trình")
            break

        case _:
            print("Lựa chọn không hợp lệ")