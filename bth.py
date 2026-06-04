blood_inventory = [
    "BL001-Nguyen Van A-O+-250-31/12/2026",
    "BL002-Tran Thi B-A--350-15/11/2026",
    "BL003-Le Van C-AB+-250-20/10/2026"
]

def find_blood_bag_index(inventory, bag_id):
    """
    Quét kho máu để tìm vị trí của túi máu dựa trên mã ID.
    Hàm tự động chuẩn hóa mã đầu vào trước khi tiến hành so sánh.
    """
    clean_id = bag_id.strip().upper()
    for index, item in enumerate(inventory):
        parts = item.split("-")
        if parts[0] == clean_id:
            return index
    return -1


def input_non_empty_string(message, error_message):
    """Ép người dùng bắt buộc phải nhập chữ, chống bẫy nhấn Enter hoặc gõ dấu cách."""
    while True:
        user_input = input(message).strip()
        if not user_input:
            print(error_message)
            continue
        return user_input

def display_inventory(inventory):
    """Chức năng 1: Bóc tách chuỗi, in danh sách dạng bảng và tính tổng thể tích máu."""
    print("\n--- DANH SÁCH KHO MÁU ---")
    if not inventory:
        print("Kho máu hiện chưa có túi máu nào.")
        return

    print(f"{'Mã Túi':<7} | {'Người Hiến':<16} | {'Nhóm Máu':<8} | {'Thể Tích':<8} | Ngày Hết Hạn")
    print("-" * 62)
    
    total_volume = 0
    for item in inventory:
        parts = item.split("-")
        bag_id = parts[0]
        donor_name = parts[1]
        blood_type = parts[2]
        volume = int(parts[3])
        expiry_date = parts[4]
        total_volume += volume
        
        print(f"{bag_id:<7} | {donor_name:<16} | {blood_type:<8} | {volume:<3} ml   | {expiry_date}")
        
    print("-" * 62)
    print(f"Tổng thể tích máu trong kho: {total_volume} ml.")


def add_blood_bag(inventory):
    """Chức năng 2: Tiếp nhận túi máu mới, chuẩn hóa chuỗi và nối dữ liệu lưu trữ."""
    print("\n--- NHẬP TÚI MÁU MỚI ---")
    
    while True:
        bag_id = input("Nhập mã túi máu mới: ").strip().upper()
        if not bag_id:
            print("\nLỗi: Mã túi máu không được để trống!")
            return
        if find_blood_bag_index(inventory, bag_id) != -1:
            print(f"\nLỗi: Mã túi máu {bag_id} đã tồn tại! Vui lòng nhập mã khác.")
            return
        break

    donor_name = input_non_empty_string("Nhập tên người hiến: ", "\nLỗi: Tên người hiến không được để trống!")
    donor_name = donor_name.title()

    blood_type = input("Nhập nhóm máu: ").strip().upper()

    while True:
        volume_input = input("Nhập thể tích (ml): ").strip()
        try:
            volume = int(volume_input)
            if volume <= 0:
                print("\nLỗi: Thể tích phải là số nguyên lớn hơn 0!")
                return
            break
        except ValueError:
            print("\nLỗi: Thể tích phải là số nguyên lớn hơn 0!")
            return

    expiry_date = input("Nhập ngày hết hạn (DD/MM/YYYY): ").strip()

    blood_data_list = [bag_id, donor_name, blood_type, str(volume), expiry_date]
    new_blood_bag_string = "-".join(blood_data_list)
    
    inventory.append(new_blood_bag_string)
    print(f"\nThành công: Đã nhập túi máu {bag_id} vào kho!")


def update_expiry(inventory):
    """Chức năng 3: Sửa đổi ngày hết hạn dựa trên cơ chế bẻ chuỗi và ghi đè chỉ mục."""
    print("\n--- GIA HẠN / SỬA NGÀY HẾT HẠN ---")
    target_id = input("Nhập mã túi máu cần cập nhật: ").strip().upper()
    
    if not target_id:
        print("\nLỗi: Mã túi máu không được để trống!")
        return

    index = find_blood_bag_index(inventory, target_id)
    if index == -1:
        print(f"\nLỗi: Không tìm thấy túi máu {target_id} trong kho!")
        return
    new_date = input("Nhập ngày hết hạn mới: ").strip()
    
    temp_parts = inventory[index].split("-")
    temp_parts[4] = new_date
    updated_string = "-".join(temp_parts)
    
    inventory[index] = updated_string
    print(f"\nThành công: Đã cập nhật ngày hết hạn cho túi máu {temp_parts[0]}!")


def remove_blood_bag(inventory):
    """Chức năng 4: Xuất kho hoặc hủy bỏ túi máu ra khỏi hệ thống quản lý."""
    print("\n--- XUẤT / HỦY TÚI MÁU ---")
    target_id = input("Nhập mã túi máu cần xuất/hủy: ").strip().upper()
    
    if not target_id:
        print("\nLỗi: Mã túi máu không được để trống!")
        return

    index = find_blood_bag_index(inventory, target_id)
    if index == -1:
        print(f"\nLỗi: Không tìm thấy túi máu {target_id} trong kho!")
        return

    removed_item = inventory.pop(index)
    actual_id = removed_item.split("-")[0]
    
    print(f"\nThành công: Đã xuất túi máu {actual_id} khỏi kho!")

def main():
    while True:
        print('''
=== HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ===
1. Xem danh sách túi máu trong kho
2. Nhập túi máu mới
3. Gia hạn / Sửa ngày hết hạn
4. Xuất / Hủy túi máu
5. Thoát chương trình 
========================================''')
        choice = input('Chọn chức năng (1-5): ')
        match choice:
            case '1':
                display_inventory(blood_inventory)
            case '2':
                add_blood_bag(blood_inventory)
            case '3':
                update_expiry(blood_inventory)
            case '4':
                remove_blood_bag(blood_inventory)
            case '5':
                print('Cảm ơn bác sĩ đã sử dụng hệ thống. Hẹn gặp lại!')
                break
            case _:
                print('Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!')
                
main()