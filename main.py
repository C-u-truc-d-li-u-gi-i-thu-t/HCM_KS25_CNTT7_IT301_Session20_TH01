"""Chương trình menu dòng lệnh tra cứu kho trang sức PNJ. Chạy: python main.py"""
from kho_trang_suc import make_stock, check_code, find_item, add_item


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== PNJ - TRA CỨU KHO TRANG SỨC =====")
    print("1. Xem kho")
    print("2. Tra mã sản phẩm")
    print("3. Thêm sản phẩm")
    print("4. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    items = make_stock()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        match choice:
            case "1":
                for position, (code, name) in enumerate(items):
                    print(f"{position}. {code} | {name}")
            case "2":
                code = input("Mã sản phẩm: ")
                try:
                    normalized_code = check_code(code)
                    position, checks = find_item(items, normalized_code)

                    if position is None:
                        print(f"Không có {normalized_code} ({checks} lần xét)")
                    else:
                        found_code, name = items[position]
                        print(f"Tìm thấy {found_code} | {name} "
                              f"ở vị trí {position} ({checks} lần xét)")
                except ValueError as error:
                    print(f"Lỗi: {error}") 
            case "3":
                code = input("Mã sản phẩm: ")
                name = input("Tên sản phẩm: ")

                try:
                    normalized_code, position = add_item(items,  code, name)
                    print(f"Đã thêm {normalized_code} ở vị trí {position}")
                except ValueError as error:
                    print(f"Lỗi: {error}")
            case "4":
                print(f"Kho có {len(items)} sản phẩm. Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
