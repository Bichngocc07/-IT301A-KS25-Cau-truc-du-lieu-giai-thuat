
"""Chương trình menu dòng lệnh quầy thuốc Long Châu.
Chạy: python main.py
"""

from quay_thuoc import make_shelf, receive, sell


def show_menu():
    """In menu chính."""
    print()
    print("===== NHÀ THUỐC LONG CHÂU - QUẦY THUỐC =====")
    print("1. Xem quầy thuốc")
    print("2. Nhập thuốc")
    print("3. Tra cứu thuốc")
    print("4. Bán thuốc")
    print("5. Thoát")


def show_shelf(shelf):
    """Hiển thị danh sách thuốc và thông tin mảng động."""
    for i, drug in enumerate(shelf.items(), start=1):
        print(f"{i}. {drug[0]} | {drug[1]} | {drug[2]} hộp")

    print(
        f"Đang lưu {shelf.size()}/{shelf.capacity()} ô, "
        f"đã chép {shelf.copies} lần"
    )


def main():
    """Vòng lặp menu chính."""
    shelf = make_shelf()

    while True:
        show_menu()
        choice = input("Chọn chức năng: ").strip()

        if choice == "1":
            show_shelf(shelf)

        elif choice == "2":
            code = input("Nhập mã thuốc: ")
            name = input("Nhập tên thuốc: ")
            qty = input("Nhập số hộp: ")

            try:
                result, drug = receive(shelf, code, name, qty)

                if result == "cộng":
                    print(f"Đã cộng thêm {drug[0]}: còn {drug[2]} hộp.")
                else:
                    print(f"Đã thêm mới {drug[0]}: {drug[1]}, còn {drug[2]} hộp.")

            except ValueError as e:
                print(f"Lỗi: {e}")

        elif choice == "3":
            code = input("Nhập mã thuốc cần tìm: ")
            index = shelf.find(code)

            if index is None:
                print(
                    f"Không có thuốc này "
                    f"(so sánh {shelf.checks} mã)."
                )
            else:
                drug = shelf.get(index)
                print(
                    f"Vị trí {index + 1}: {drug[1]}, "
                    f"còn {drug[2]} hộp "
                    f"(so sánh {shelf.checks} mã)."
                )

        elif choice == "4":
            code = input("Nhập mã thuốc cần bán: ")
            qty = input("Nhập số hộp cần bán: ")

            try:
                drug = sell(shelf, code, qty)
                print(f"Đã bán {code}: còn {drug[2]} hộp.")

            except ValueError as e:
                print(f"Lỗi: {e}")

        elif choice == "5":
            print("Cảm ơn bạn đã sử dụng chương trình!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
