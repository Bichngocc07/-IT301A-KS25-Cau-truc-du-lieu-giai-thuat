
"""Chương trình menu dòng lệnh lịch suất chiếu Galaxy Cinema. Chạy: python main.py"""
from suat_chieu import make_shows, add_show, sort_shows, book


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GALAXY CINEMA - LỊCH SUẤT CHIẾU =====")
    print("1. Xem suất chiếu")
    print("2. Thêm suất chiếu")
    print("3. Đặt vé")
    print("4. Thoát")


def main():
    """Vòng lặp menu; chức năng 1 có menu phụ (1. Theo giờ chiếu, 2. Theo ghế trống); lỗi in "Lỗi: <thông báo>"."""

    shows = make_shows()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            print("1. Theo giờ chiếu")
            print("2. Theo ghế trống")

            sub_choice = input("Xếp theo (1-2): ").strip()

            if sub_choice not in ("1", "2"):
                print("Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.")
                continue

            try:
                mode = "gio" if sub_choice == "1" else "ghe"
                rows, passes = sort_shows(shows, mode)

                for show in rows:
                    code, movie, time, seats = show

                    if seats == 0:
                        seat_text = "Hết vé"
                    else:
                        seat_text = str(seats) + " ghế trống"

                    print(f"{code} | {time} | {movie} | {seat_text}")

                print(f"(xếp xong sau {passes} lượt)")

            except ValueError as error:
                print("Lỗi: " + str(error))

        elif choice == "2":
            code = input("Mã suất: ")
            movie = input("Tên phim: ")
            time = input("Giờ chiếu (HH:MM): ")
            seats = input("Số ghế trống: ")

            try:
                new_code = add_show(shows, code, movie, time, seats)
                print("Đã thêm suất " + new_code)

            except ValueError as error:
                print("Lỗi: " + str(error))

        elif choice == "3":
            code = input("Mã suất: ")
            tickets = input("Số vé: ")

            try:
                remaining = book(shows, code, tickets)
                print(f"Đặt vé thành công. Còn {remaining} ghế")

            except ValueError as error:
                print("Lỗi: " + str(error))

        elif choice == "4":
            print("Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
