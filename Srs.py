qty_laptop = 0
qty_phone = 0
qty_tablet = 0

while True:
    print("========== HỆ THỐNG QUẢN LÝ KHO ==========")
    print("1. Xem báo cáo tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo tồn kho thấp")
    print("0. Thoát chương trình")
    choice = input("Chọn chức năng: ")

    if choice == "0":
        print("Đã thoát chương trình.")
        break

    elif choice == "1":
        print("===== BÁO CÁO TỒN KHO =====")
        print(f"Laptop ({qty_laptop}): " + "*" * qty_laptop)
        print(f"Laptop ({qty_phone}): " + "*" * qty_phone)
        print(f"Laptop ({qty_tablet}): " + "*" * qty_tablet)

    elif choice == "2":
        print("===== NHẬP KHO =====")
        print("1. Laptop")
        print("2. Phone")
        print("3. Tablet")
        product = input("Chọn sản phẩm: ")
        while True:
            amount = int(input("Nhập số lượng cần nhập: "))
            if amount < 0:
                print("Lỗi: Không được nhập số âm!")
                continue
            break

        if product == "1":
            qty_laptop += amount
            print("Đã nhập Laptop thành công.")

        elif product == "2":
            qty_phone += amount
            print("Đã nhập Phone thành công.")

        elif product == "3":
            qty_tablet += amount
            print("Đã nhập Tablet thành công.")

        else:
            print("Sản phẩm không hợp lệ!")

    elif choice == "3":
        print("===== XUẤT KHO =====")
        print("1. Laptop")
        print("2. Phone")
        print("3. Tablet")
        product = input("Chọn sản phẩm: ")
        while True:
            amount = int(input("Nhập số lượng cần xuất: "))
            if amount < 0:
                print("Lỗi: Không được nhập số âm!")
                continue
            break

        if product == "1":
            if amount > qty_laptop:
                print("Không đủ Laptop trong kho!")
            else:
                qty_laptop -= amount
                print("Xuất Laptop thành công.")

        elif product == "2":
            if amount > qty_phone:
                print("Không đủ Phone trong kho!")
            else:
                qty_phone -= amount
                print("Xuất Phone thành công.")

        elif product == "3":
            if amount > qty_tablet:
                print("Không đủ Tablet trong kho!")
            else:
                qty_tablet -= amount
                print("Xuất Tablet thành công.")

        else:
            print("Sản phẩm không hợp lệ!")

    elif choice == "4":
        print("===== CẢNH BÁO TỒN KHO =====")
        low_stock = False
        if qty_laptop < 5:
            print("Laptop sắp hết hàng!")
            low_stock = True
        if qty_phone < 5:
            print("Phone sắp hết hàng!")
            low_stock = True
        if qty_tablet < 5:
            print("Tablet sắp hết hàng!")
            low_stock = True
        if low_stock == False:
            print("Tất cả sản phẩm đều đủ hàng.")
    else:
        print("Lựa chọn không hợp lệ! Vui lòng chọn từ 0 đến 4.")