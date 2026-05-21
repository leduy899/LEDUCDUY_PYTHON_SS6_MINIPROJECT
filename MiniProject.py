qty_laptop = 0
qty_phone = 0
qty_tablet = 0
while True:
    print("\n--- MENU QUAN LY KHO ---")
    print("1. Xem bao cao ton kho")
    print("2. Nhap kho")
    print("3. Xuat kho")
    print("4. Canh bao hang ton kho thap")
    print("0. Thoat chuong trinh")
    choice = input("Nhap lua chon cua ban: ")
    if choice == '0':
        break
    elif choice == '1':
        print(f"Laptop ({qty_laptop}): ", end="")
        for _ in range(qty_laptop):
            print("*", end="")
        print()
        print(f"Phone ({qty_phone}): ", end="")
        for _ in range(qty_phone):
            print("*", end="")
        print()
        print(f"Tablet ({qty_tablet}): ", end="")
        for _ in range(qty_tablet):
            print("*", end="")
        print()
    elif choice == '2':
        while True:
            item = input("Chon mat hang (1-Laptop, 2-Phone, 3-Tablet): ")
            if item in ['1', '2', '3']:
                break
            print("Lua chon khong hop le, vui long nhap lai!")
        while True:
            try:
                qty = int(input("Nhap so luong can nhap kho: "))
                if qty >= 0:
                    break
                print("Số lượng không hợp lệ, vui lòng nhập lại!")
            except ValueError:
                print("Dữ liệu không hợp lệ, vui lòng nhập một số nguyên!")
        if item == '1':
            qty_laptop += qty
        elif item == '2':
            qty_phone += qty
        elif item == '3':
            qty_tablet += qty
    elif choice == '3':
        while True:
            item = input("Chon mat hang (1-Laptop, 2-Phone, 3-Tablet): ")
            if item in ['1', '2', '3']:
                break
            print("Lua chon khong hop le, vui long nhap lai!")
        while True:
            try:
                qty = int(input("Nhap so luong can xuat kho: "))
                if qty >= 0:
                    break
                print("Số lượng không hợp lệ, vui lòng nhập lại!")
            except ValueError:
                print("Dữ liệu không hợp lệ, vui lòng nhập một số nguyên!")  
        if item == '1':
            if qty <= qty_laptop:
                qty_laptop -= qty
            else:
                print("Không đủ hàng")
        elif item == '2':
            if qty <= qty_phone:
                qty_phone -= qty
            else:
                print("Không đủ hàng")
        elif item == '3':
            if qty <= qty_tablet:
                qty_tablet -= qty
            else:
                print("Không đủ hàng")
    elif choice == '4':
        if qty_laptop < 10:
            print(f"[CẢNH BÁO] Mặt hàng Laptop sắp hết (Chỉ còn {qty_laptop} sản phẩm)")
        if qty_phone < 10:
            print(f"[CẢNH BÁO] Mặt hàng Phone sắp hết (Chỉ còn {qty_phone} sản phẩm)")
        if qty_tablet < 10:
            print(f"[CẢNH BÁO] Mặt hàng Tablet sắp hết (Chỉ còn {qty_tablet} sản phẩm)")
    else:
        print("Lua chon sai, vui long lap lai menu.")