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
    list_items = make_stock()
    while True:
        show_menu()
        choice = input("Nhập lựa chọn của bạn (1-4): ")

        match choice:
            case "1":
                for i, (code, name) in enumerate(list_items):
                    print(f"{i + 1}. Mã: {code} | Sản phẩm: {name}")
                # count = 1
                # for i in list_items:
                #     print(f"{count}. Mã: {i[0]} | Sản phẩm: {i[1]}")
                #     count += 1
            case "2":
                try: 
                    product_code = input("Mã sản phẩm: ")
                    code = check_code(product_code)
                    pos, count = find_item(list_items, product_code)

                    if pos is not None:
                        print(f"Đã tìm thấy {code} | {list_items[pos][1]} ở vị trí {pos} ({count} lần xét)")
                    else:
                        print(f"Không có {code} ({count} lần xét)")
                except ValueError as e:
                    print(f"Lỗi: {e}")

            case "3":
                try:
                    product_code = input("Mã sản phẩm: ")
                    product_name = input("Tên sản phẩm: ")

                    code, pos = add_item(list_items, product_code, product_name)

                    print(f"Đã thêm {code} ở vị trí {pos}")

                except ValueError as e:
                    print(f"Lỗi: {e}")

            case "4":
                print("Thoát chương trình.....")
                break
            case _:
                print("Lỗi: Lựa chọn không hợp lệ, vui lòng nhập lại")
                

if __name__ == "__main__":
    main()
