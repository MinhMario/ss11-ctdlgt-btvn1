"""Chương trình menu dòng lệnh kiểm tra mẫu in Sapo. Chạy: python main.py"""
from mau_in import make_templates, clean, check_template, is_balanced, add_template


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SAPO - MẪU IN HÓA ĐƠN =====")
    print("1. Xem các mẫu in")
    print("2. Thêm mẫu in")
    print("3. Kiểm tra một mẫu")
    print("4. Thoát")


def handle_check():
    """Xử lý chức năng 3: kiểm tra một mẫu in theo chế độ chỉ báo đúng/sai hoặc chi tiết lỗi."""
    print("1. Chỉ báo đúng/sai  2. Chi tiết lỗi")
    mode = input("Chọn cách kiểm tra: ").strip()
    if mode not in ("1", "2"):
        print("Lựa chọn không hợp lệ.")
        return

    raw_text = input("Mẫu in: ")
    try:
        cleaned = clean(raw_text)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return

    if mode == "1":
        print("Hợp lệ" if is_balanced(cleaned) else "Không hợp lệ")
    else:
        error_message = check_template(cleaned)
        print("Hợp lệ" if error_message is None else error_message)


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    templates = make_templates()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-4): ").strip()
        except EOFError:
            break

        if choice == "1":
            for index, template in enumerate(templates, start=1):
                print(f"{index}. {template}")
        elif choice == "2":
            raw_text = input("Mẫu in: ")
            try:
                add_template(templates, raw_text)
                print(f"Đã thêm mẫu {len(templates)}.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            handle_check()
        elif choice == "4":
            print("Đã lưu các mẫu in. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
