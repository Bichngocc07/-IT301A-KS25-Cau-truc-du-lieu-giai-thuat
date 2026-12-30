
"""Chương trình menu dòng lệnh lịch suất chiếu CGV. Chạy: python main.py"""
from suat_chieu import make_shows, sort_shows, book, still_open


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CGV - LỊCH SUẤT CHIẾU =====")
    print("1. Xem lịch theo tiêu chí")
    print("2. Đặt vé")
    print("3. Xem suất còn vé")
    print("4. Thoát")


def show_rows(rows):
    """Có sẵn. In từng dòng "1. S02 | 09:15 | P1 | Doraemon | 120 ghế"."""
    for k, (code, film, time, room, seats) in enumerate(rows, 1):
        print("%d. %s | %s | P%d | %s | %d ghế" % (k, code, time, room, film, seats))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    shows = make_shows()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        try:
            if choice == "1":
                print("1. Theo giờ chiếu")
                print("2. Nhiều ghế trống nhất")
                print("3. Theo tên phim")

                criterion = input("Chọn tiêu chí (1-3): ").strip()

                if criterion not in ("1", "2", "3"):
                    raise ValueError("Tiêu chí phải là 1, 2 hoặc 3")

                rows = sort_shows(shows, int(criterion))
                show_rows(rows)

            elif choice == "2":
                code = input("Mã suất: ").strip()
                tickets_text = input("Số vé: ").strip()

                try:
                    tickets = int(tickets_text)
                except ValueError:
                    # Dữ liệu không phải số nguyên.
                    raise ValueError("Số vé phải từ 1 đến " + str(
                        next((s[4] for s in shows
                              if s[0].upper() == code.upper()), 0)
                    ))

                remaining = book(shows, code, tickets)
                print("Đã đặt vé suất %s, còn %d ghế" %
                      (code.upper(), remaining))

            elif choice == "3":
                rows = still_open(shows)
                show_rows(rows)

            elif choice == "4":
                print("Tạm biệt!")
                break

            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")

        except ValueError as error:
            print("Lỗi:", error)


if __name__ == "__main__":
    main()
