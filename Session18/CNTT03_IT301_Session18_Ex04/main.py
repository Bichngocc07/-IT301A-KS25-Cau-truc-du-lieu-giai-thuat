
"""Chương trình menu dòng lệnh thứ tự lên máy bay Vietjet Air. Chạy: python main.py"""
from len_may_bay import make_passengers, check_in, boarding_order, board


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETJET AIR - THỨ TỰ LÊN MÁY BAY =====")
    print("1. Xem thứ tự lên máy bay")
    print("2. Check-in hành khách")
    print("3. Mời khách lên máy bay")
    print("4. Thoát")


def main():
    """Vòng lặp menu; lỗi dữ liệu in "Lỗi: <thông báo>"."""

    passengers = make_passengers()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            # Lấy thứ tự lên máy bay, không làm thay đổi danh sách gốc.
            try:
                rows = boarding_order(passengers)

                if not rows:
                    print("Không còn khách chờ")
                else:
                    for index, passenger in enumerate(rows, start=1):
                        code, group, seat = passenger
                        print(f"{index}. {code} | {group} | ghế {seat}")

            except ValueError as error:
                print("Lỗi: " + str(error))

        elif choice == "2":
            # Nhập thông tin hành khách cần check-in.
            code = input("Mã vé: ")
            group = input("Nhóm (Hỗ trợ đặc biệt / SkyBoss / Thường): ")
            seat = input("Ghế: ")

            try:
                new_code = check_in(passengers, code, group, seat)
                print("Đã check-in " + new_code)

            except ValueError as error:
                print("Lỗi: " + str(error))

        elif choice == "3":
            # Nhập số khách cần mời lên máy bay.
            number = input("Số khách cần mời: ")

            try:
                invited = board(passengers, number)

                if invited:
                    print("Mời lên máy bay: " + ", ".join(invited))
                else:
                    print("Không còn khách chờ")

            except ValueError as error:
                print("Lỗi: " + str(error))

        elif choice == "4":
            print("Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
