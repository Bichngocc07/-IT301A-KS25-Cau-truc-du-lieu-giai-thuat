
"""Chương trình menu dòng lệnh hàng chờ bưu cục Viettel Post. Chạy: python main.py"""
from hang_cho import make_line, take_ticket, call_next, position, leave


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETTEL POST - HÀNG CHỜ NHẬN HÀNG =====")
    print("1. Xem hàng chờ")
    print("2. Lấy số")
    print("3. Gọi khách tiếp theo")
    print("4. Tra vị trí")
    print("5. Khách bỏ về")
    print("6. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in 'Lỗi: <thông báo>'."""
    line = make_line()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-6): ").strip()

        try:
            if choice == "1":
                print("Hàng chờ:", line.to_text())

            elif choice == "2":
                code = take_ticket(line)
                print(f"Đã lấy số: {code}")

            elif choice == "3":
                code = call_next(line)
                print(f"Đang gọi khách: {code}")

            elif choice == "4":
                code = input("Nhập số thứ tự cần tra: ")
                pos = position(line, code)
                print(f"Số {code.strip().upper()} đang ở vị trí {pos}")
                print(f"Có {pos - 1} người đứng trước.")

            elif choice == "5":
                code = input("Nhập số thứ tự khách bỏ về: ")
                removed = leave(line, code)
                print(f"Đã xóa khách {removed} khỏi hàng chờ.")

            elif choice == "6":
                print("Đã thoát chương trình.")
                break

            else:
                print("Lỗi: Vui lòng chọn chức năng từ 1 đến 6.")

        except (ValueError, IndexError) as e:
            print(f"Lỗi: {e}")


if __name__ == "__main__":
    main()
