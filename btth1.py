cart_items = [
         ["P001", "Dien thoai iPhone 15", 1, 25000000],
         ["P002", "Op lung Silicon", 2, 150000]
]
while True:
    print("======================================================")
    print("|           SHOPEE CART MANAGEMENT SYSTEM            |")
    print("======================================================")
    print("1. Xem chi tiết giỏ hàng & tính tổng tiền")
    print("2. Thêm sản phẩm mới / Cộng dồn số lượng")
    print("3. Cập nhật số lượng của một sản phẩm")
    print("4. Xóa sản phẩm vào giỏ hàng")
    print("5. Thoát chương trình")
    try:
        choose = int(input("Mời bạn chọn chức năng (1-5): "))
    except ValueError:
        print("Lỗi, lựa chọn không hợp lệ")
        continue
    if choose == 1:
        total = 0
        count = 0
        print("------ CHI TIẾT GIỎ HÀNG ------")
        print("| STT | MÃ SP | TÊN SẢN PHẨM | SL | ĐƠN GIÁ | THÀNH TIỀN | ")
        for i, item in enumerate(cart_items, start = 1):
            ma_sp, ten_sp, so_luong, don_gia = item
            thanh_tien = don_gia * so_luong
            total += thanh_tien
            count += so_luong
            print(f"| {ma_sp:<4} | {ten_sp:<20} | {so_luong:<5} | {don_gia:<15} | {thanh_tien:<15} ")
        print(f"Tổng số lượng sản phẩm là: {count}")
        print(f"Tổng tiền là: {total}")
    elif choose == 2:
        while True:
            code_prd = input("Nhập mã sản phẩm mới muốn thêm: ").strip().title()
            if any(code_prd == item[0] for item in cart_items):
                print("Mã sản phẩm này đã tồn tại")
            elif code_prd == "":
                print("Mã sản phẩm không được để trống")
            elif code_prd.isdigit():
                print("Mã sản phẩm không phải số")
            else:
                break
        while True:
            name_prd = input("Nhập tên sản phẩm mới muốn thêm: ").strip().title()
            if name_prd == "":
                print("Tên sản phẩm không được để trống")
            elif name_prd.isdigit():
                print("Mã sản phẩm không phải số")
            else:
                break
        sl_prd = int(input("Nhập số lượng sản phẩm muốn thêm: "))
        price_prd = float(input("Nhập đơn giá của sản phẩm: "))
        cart_items.append([code_prd, name_prd, sl_prd, price_prd])
        print("cart_items", cart_items)
    elif choose == 3:
        while True: 
            find_prd = input("Nhập mã sản phẩm muốn cập nhật số lượng: ")
            if not any(find_prd == item[0] for item in cart_items):
                print("Không tìm thấy mã sản phẩm trong danh sách")
            else:
                new_sl = int(input("Nhập số lượng muốn thay đổi: "))
                for item in cart_items:
                    if item[0] == find_prd:
                        item[2] = new_sl
                break
        print("Cập nhật thành công")
        print("cart_items", cart_items)
    elif choose == 4:
        while True:
            del_code = input("Nhập mã sản phẩm muốn xóa: ")
            if not any(del_code == item[0] for item in cart_items):
                print("Mã sản phẩm không tồn tại trong danh sách")
            elif del_code == "":
                print("Mã sản phẩm không được để trống")
            elif del_code.isdigit():
                print("Mã sản phẩm không phải số")
            else:
                for item in cart_items:
                    if item[0] == del_code:
                        cart_items.remove(item)
                        break
                break
        print("Đã xóa thành công")
        print("cart_items", cart_items)
    elif choose == 5:
        print("Thoát chương trình.......")
        break
