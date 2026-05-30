product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]

while True:
    choice = input('''
    ===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====
    1. Hiển thị danh sách sản phẩm
    2. Thêm sản phẩm mới
    3. Cập nhật thông tin sản phẩm
    4. Xóa sản phẩm theo mã
    5. Thoát chương trình 
    Nhập lựa chọn của bạn: ''')
    match choice:
        case "1":
            if product_list == []:
                print("Danh sách sản phẩm hiện đang trống.")
                continue
            print("Danh sách sản phẩm hiện tại:")
            for index, value in enumerate(product_list):
                print(f"{index + 1}. Mã SP: {value["product_id"]} | Tên: {value["product_name"]} | Giá: {value["price"]} | Số lượng: {value["quantity"]}")
        case "2":
            product_id = input("- Nhập mã sản phẩm: ").strip().upper()

            check = False
            for value in product_list:
                if value.get("product_id") == product_id:
                    print("Mã sản phẩm bị trùng")
                    check = True
                    break

            if not check:
                product_name = input("- Nhập tên sản phẩm: ")

                input_price = input("- Nhập giá sản phẩm: ")
                price = float(input_price)
                if price <= 0:
                    print("Giá không hợp lệ!")
                    continue
                
                input_quantity = input("- Nhập số lượng sản phẩm: ")
                quantity = int(input_quantity)
                if quantity <= 0:
                    print("Số lượng không hợp lệ")
                    continue
                
                new_product = {
                    "product_id": product_id,
                    "product_name": product_name,
                    "price": price,
                    "quantity": quantity
                }

                product_list.append(new_product)

        case "3":
            update_product_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()
            print("Không tìm thấy mã sản phẩm cần cập nhật")
        case "4":
            delete_product_id = input("Nhập mã sản phẩm cần xóa: ")
            print("Không tìm thấy mã sản phẩm cần xóa")
        case "5":
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
