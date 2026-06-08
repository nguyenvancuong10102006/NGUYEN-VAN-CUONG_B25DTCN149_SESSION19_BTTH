orders = [
        {
            "id": "HD01",
            "name": "Dai ly Hoang Long",
            "price": 45000000,
            "status": "Paid"
        },
        {
            "id": "HD02",
            "name": "Tap hoa Minh Thu",
            "price": 15000000,
            "status": "Unpaid"
        },
        {
            "id": "HD03",
            "name": "Dai ly Thanh Cong",
            "price": 70000000,
            "status": "Paid"
        }
    ]

def show_orders(orders_list):
    print("\n===== DANH SÁCH ĐƠN HÀNG =====")
    if len(orders_list) == 0:
        print("[Lỗi]: Hiện tại chưa có đơn hàng nào trong hệ thống!")
        return
    print("-" * 85)
    print(f"{'MÃ ĐƠN':<10} {'TÊN ĐẠI LÝ':<30} {'GIÁ TRỊ (VND)':>20} {'TRẠNG THÁI':>20}")
    print("-" * 85)
    for order in orders_list:
        print(f"{order['id']:<10} {order['name']:<30} {order['price']:>20,} {order['status']:>20}")
    print("-" * 85)

def create_order(orders_list):
    print("\n===== TẠO MỚI ĐƠN HÀNG =====")
    while True:
        order_id = input("Nhập mã đơn hàng: ").strip().upper()
        if order_id == "":
            print("[Lỗi]: Mã đơn hàng không được để trống!")
            continue
        break

    for order in orders_list:
        if order["id"] == order_id:
            print("ERR-01 - [Lỗi]: Mã đơn hàng này đã tồn tại trong hệ thống!")
            return

    while True:
        agent_name = input("Nhập tên đại lý: ").strip()
        if agent_name == "":
            print("[Lỗi]: Tên đại lý không được để trống!")
            continue
        break

    while True:
        try:
            price = int(input("Nhập giá trị đơn hàng (VND): "))
            if price <= 0:
                print("ERR-02 - [Lỗi]: Giá trị đơn hàng phải là số tiền lớn hơn 0!")
                continue
            break
        except ValueError:
            print("ERR-02 - [Lỗi]: Giá trị đơn hàng phải là số tiền lớn hơn 0!")
    new_order = {
        "id": order_id,
        "name": agent_name,
        "price": price,
        "status": "Unpaid"
    }
    orders_list.append(new_order)
    print(f"\n[Thành công]: Đã tạo đơn hàng {order_id} thành công!")

def update_payment_status(orders_list):
    print("\n===== CẬP NHẬT TRẠNG THÁI THANH TOÁN =====")
    if len(orders_list) == 0:
        print("[Lỗi]: Hiện tại chưa có đơn hàng nào trong hệ thống!")
        return

    order_id = input("Nhập mã đơn hàng cần cập nhật: ").strip().upper()
    for order in orders_list:
        if order["id"] == order_id:
            if order["status"] == "Paid":
                print("ERR-04 - [Lỗi]: Đơn hàng này đã được thanh toán trước đó!")
                return
            order["status"] = "Paid"
            print(f"[Thành công]: Đơn hàng {order_id} đã được cập nhật trạng thái ĐÃ THANH TOÁN.")
            return
    print(f"ERR-03 - [Lỗi]: Không tìm thấy đơn hàng nào có mã {order_id}!")

def calculate_financials(orders_list):
    total_revenue = 0
    for order in orders_list:
        if order["status"] == "Paid":
            total_revenue += order["price"]

    if total_revenue >= 100_000_000:
        discount_percent = 5
    else:
        discount_percent = 0

    discount_amount = total_revenue * discount_percent / 100
    return (total_revenue,discount_percent,discount_amount)

def show_financial_report(orders_list):
    print("\n===== BÁO CÁO DOANH THU =====")
    total_revenue, discount_percent, discount_amount = (calculate_financials(orders_list))
    print(f"Tổng doanh thu thực tế: {total_revenue:,.0f} VND")
    print(f"Tỷ lệ chiết khấu: {discount_percent}%")
    print(f"Tiền chiết khấu: {discount_amount:,.0f} VND")

def main():
    
    while True:
        print("""
========================================================
            QUẢN LÝ ĐƠN HÀNG - AGENT ORDER
========================================================
1. Xem danh sách đơn hàng hiện có
2. Tạo mới đơn hàng đại lý
3. Cập nhật trạng thái thanh toán
4. Tính tổng doanh thu & Chiết khấu
5. Thoát chương trình
========================================================
        """)
        try:
            choice = int(input("Mời chọn chức năng (1-5): "))
        except ValueError:
            print("\nERR-05 - [Lỗi]: Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 5!")
            continue

        match choice:
            case 1:
                show_orders(orders)

            case 2:
                create_order(orders)

            case 3:
                update_payment_status(orders)

            case 4:
                show_financial_report(orders)

            case 5:
                print("Thoát chương trình !")
                break

            case _:
                print("\nERR-05 - [Lỗi]: Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 5!")
main()