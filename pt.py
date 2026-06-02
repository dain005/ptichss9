order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]

while True:
    print("===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Cập nhật danh sách đơn hàng")
    print("3. Thống kê đơn hàng theo trạng thái")
    print("4. Thoát chương trình")
    while True:
        choice = int(input("Mời nhập lựa chọn: "))
        if choice > 0 and choice < 5:
            break
        else:
            print("lựa chọn không hợp lệ!!!")
            continue
    match choice:
        case 1:
            if len(order_list) >0:
                print("Danh sách đơn hàng hiện tại:")
                for index, value in enumerate(order_list,1):
                    print(f"{index}. {value}")
            else:
                print("Danh sách đơn hàng hiện đang trống.")
        case 2:
            while True:
                print("----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----")
                print("1. Thêm đơn hàng mới")
                print("2. Sửa đơn hàng theo vị trí")
                print("3. Xóa đơn hàng theo vị trí")
                print("4. Quay lại menu chính")
                while True:
                    choices = int(input("Mời nhập lựa chọn: "))
                    if choices > 0 and choices < 5:
                        break
                    else:
                        print("lựa chọn không hợp lệ!!!")
                        continue
                match choices:
                    case 1:
                        id = input("Mời nhập mã đơn hàng: ").strip().upper()
                        status = input("Mời nhập trạng thái: ").strip().upper()
                        text = f"{id} - {status}"
                        order_list.append(text)
                    case 2:
                        while True:
                            index = int(input("Mời nhập giá trị cần sửa: "))
                            index -= 1
                            if index < 0 and index > len(order_list):
                                print("Vị trí không hợp lệ!!!")
                                continue
                            else:
                                break
                        id = input("Mời nhập mã đơn hàng mới: ").strip().upper()
                        status = input("Mời nhập trạng thái mới: ").strip().upper()
                        text = f"{id} - {status}"
                        order_list[index] = text
                    case 3:
                        while True:
                            index = int(input("Mời nhập giá trị cần xóa: "))
                            index -= 1
                            if index < 0 and index > len(order_list):
                                print("Không tồn tại đơn hàng ở vị trí này")
                                continue
                            else:
                                break
                        del_order = order_list.pop(index)
                        print(del_order)
                    case 4:
                        break
        case 3:
            count_pending = 0
            count_delivering = 0
            count_completed = 0
            count_cancelled = 0
            for order in order_list:
                if " - " in order:
                    parts = order.split(" - ")
                    status = parts[1].strip().upper()
                    if status == "PENDING":
                        count_pending += 1
                    elif status == "DELIVERING":
                        count_delivering += 1
                    elif status == "COMPLETED":
                        count_completed += 1
                    elif status == "CANCELLED":
                        count_cancelled += 1
            total_orders = len(order_list)
            print("===== THỐNG KÊ ĐƠN HÀNG =====")
            print(f"PENDING: {count_pending}")
            print(f"DELIVERING: {count_delivering}")
            print(f"COMPLETED: {count_completed}")
            print(f"CANCELLED: {count_cancelled}")
            print(f"Tổng số đơn hàng: {total_orders}")
        case 4:
            break