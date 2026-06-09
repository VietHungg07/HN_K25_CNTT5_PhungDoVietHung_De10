list_product = [
]
# ham phu tu dong tinh ty le va sep hang:
def type_product(error, number):
    ty_le_loi = (error / number)*100
    if ty_le_loi < 1:
        return ty_le_loi,"Xuất sắc"
    elif ty_le_loi <= 1 and ty_le_loi < 5:
        return ty_le_loi,"Đạt chuẩn"
    elif ty_le_loi <= 5 and ty_le_loi < 10:
        return ty_le_loi,"Cảnh báo (Cần cải tiến)"
    else :
        return ty_le_loi,"Rủi ro (Xem xét chấm dứt)"
    
    
#ham hien thi
def display_product(list_product):
    if len(list_product) == 0:
        print("Danh sách hiện đang trống !")
        return
    print("-----Danh sách sản phẩm-----")
    print("Mã  | Tên công ty  | Tên hàng   | Số lượng  | Hàng lỗi  | Tỷ lệ lỗi | Hạng   ")
    for product in list_product:
        print(f"{product['id']} | {product['factory']} | {product['name']} | {product['number']} | {product['error']} | {product['ty_le_loi']} | {product['type']}")
# ham them
def add_product(list_product):
    while True:
        id = input("Nhập mã hàng: ").strip().upper()
        if id == "":
            print("Mã không được để trống !")
            continue
        flag = True
        for product in list_product:
            if product['id'] == id:
                print("Mã hàng đã tồn tại !")
                flag = False
        if flag:
            break
    while True:
        factory = input("Nhập nhà cung cấp: ").strip()
        if factory == "":
            print("Lỗi không được để trống !")
            continue
        break
    while True:
        name = input("Nhập tên mặt hàng: ").strip()
        if name == "":
            print("Lỗi không được để trống !")
            continue
        break
    while True:
        try:
            number = int(input("Nhập số lượng hàng đã giao: "))
            if number < 0:
                print("Số hàng đã giao phải là số nguyên và lớn hơn 0.")
                continue
        except ValueError:
            print("Lỗi: Hãy nhập số nguyên.")
            continue
        break
    while True:
        try:
            error = int(input("Nhập số lượng hàng lỗi: "))
            if error < 0 or error > number:
                print("Số lượng hàng hóa bị lỗi phải lớn hơn 0 phải nhỏ hơn hoặc bằng Tổng số lượng hàng đã giao.")
                continue
        except ValueError:
            print("Lỗi: Hãy nhập số nguyên.")
            continue
        break
    ty_le_loi,type = type_product(error, number)
    new_product = {
        'id':id,
        'factory': factory,
        'name': name,
        'number': number,
        'error': error,
        'ty_le_loi': ty_le_loi,
        'type': type
    }
    list_product.append(new_product)
    print(" Đã thêm nhà cung cấp mới !")
# ham cap nhat
def update_product (list_product):
    while True:
        id = input("Nhập mã NCC cần cập nhật: ").strip().upper()
        if id == "":
            print("Lỗi không được để trống !")
            continue
        for product in list_product:
            if product['id'] == id:
                while True:
                    try:
                        new_number = int(input("Nhập số lượng hàng đã giao: "))
                        if new_number < 0:
                            print("Số hàng đã giao phải là số nguyên và lớn hơn 0.")
                            continue
                    except ValueError:
                        print("Lỗi: Hãy nhập số nguyên.")
                        continue
                    break
                while True:
                    try:
                        new_error = int(input("Nhập số lượng hàng lỗi: "))
                        if new_error < 0 or new_error > new_number:
                            print("Số lượng hàng hóa bị lỗi phải lớn hơn 0 phải nhỏ hơn hoặc bằng Tổng số lượng hàng đã giao.")
                            continue
                    except ValueError:
                        print("Lỗi: Hãy nhập số nguyên.")
                        continue
                    break
                product['number'] = new_number
                product['error'] = new_error
                product['ty_le_loi'],product['type'] = type_product(new_error, new_number)
                print("Đã cập nhật NCC !")
        else:
            print(" Không tìm thấy NCC !")
            break
#ham xoa
def delete_product(list_product):
    while True:
        id = input("Nhập mã NCC muốn xóa: ").strip().upper()  
        if id == "":
            print("Lỗi không được để trống !")
            continue
        for product in list_product:
            if product['id'] == id:
                    confirm = input("Bạn có chắc muốn xóa NCC (Y/N)").strip().upper()
                    if confirm == "":
                        print("Lỗi không được để trống !")
                        continue
                    elif confirm != "Y" and confirm != "N":
                        print("Chỉ được nhập Y/N !")  
                        return   
                    elif confirm == "Y":
                        list_product.remove(product)
                        print("Đã xóa NCC !")
                    elif confirm == "N":
                        print("Đã hủy xóa NCC !")
        else:
            print(" Không tìm thấy NCC !")
            break  
#thong ke
def thongke_product(list_product):
    xuat_sac = 0
    dat = 0
    canh_bao = 0
    rui_ro = 0
    for product in list_product:
        if product['type'] == "Xuất sắc":
            xuat_sac += 1
        elif product['type'] == "Đạt chuẩn":
            dat += 1
        elif product['type'] == "Cảnh báo (Cần cải tiến)":
            canh_bao += 1
        elif product['type'] == "Rủi ro (Xem xét chấm dứt)":
            rui_ro += 1
    print("----THONG KE----")
    print(f"""Xuất sắc: {xuat_sac}
Đạt chuẩn: {dat}
Cảnh báo: {canh_bao}
Rủi ro: {rui_ro}  
""")
# ham tim kiem
def find_product(list_product):
    while True:
        print("""---MENU---
1.Tìm theo tên
2. Tìm theo MÃ
3. Thoát""")
        choice = input("Nhập lựa chọn !")
        if choice != 1 and choice != 2:
            print("Lỗi không hợp lệ. Vui lòng chọn lại !")
        elif choice == "1":
            name = input("Nhập tên NCC cần tìm:").strip().lower()
            for i in list_product:
                if name == i['name']:
                    print(f"{i}")
        elif choice == "2":
            id = input("Nhập mã NCC cần tìm:").strip().upper()
            for i in list_product:
                if id == i['id']:
                    print(f"{i}")
        elif choice == "3":
            print("Đã thoát")
            break
            

                 
while True:
    
    print("""
---------------MENU--------------
1. Hiển thị danh sách đối tác.
2. Thêm nhà cung cấp mới.
3. Cập nhật dữ liệu kiểm hàng
4. Xóa nhà cung cấp
5. Tìm kiếm nhà cung cấp
6. Thống kê chất lượng nguồn cung
7. Thoát chương trình
                  """)
    choice = input("Mời nhập lựa chọn: ")
    if choice != "1" and choice != "2" and choice != "3" and choice != "4" and choice != "5" and choice != "6" and choice != "7":
        print("Lỗi không hợp lệ ! Vui lòng chọn lại.")
    elif choice == "1":
        display_product(list_product)
    elif choice == "2":
        add_product(list_product)
    elif choice == "3":
        update_product(list_product)
    elif choice == "4":
        delete_product(list_product)
    elif choice =="6":
        thongke_product(list_product)
    elif choice == "7":
        print("Đã thoát chương trình !")
        break
    elif choice =="5":
        find_product(list_product)

