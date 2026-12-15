
"""Chương trình menu dòng lệnh danh sách Xem tiếp FPT Play. Chạy: python main.py"""
from xem_tiep import make_list, watch, finish, next_show


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== FPT PLAY - XEM TIẾP =====")
    print("1. Xem danh sách")
    print("2. Mở một chương trình")
    print("3. Xem tiếp")
    print("4. Đánh dấu đã xem xong")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in 'Lỗi: <thông báo>'."""
    shows = make_list()

    while True:
        show_menu()
        choice = input("Chọn chức năng: ").strip()

        try:
            if choice == "1":
                print(shows.to_text())
                print(f"Có {shows.count()} chương trình")

            elif choice == "2":
                name = input("Tên chương trình: ")
                removed = watch(shows, name)

                print(f"Đang xem: {name.strip()}.")

                if removed is not None:
                    print(f"Đã bỏ chương trình cũ nhất: {removed}.")

            elif choice == "3":
                name = next_show(shows)

                if name is not None:
                    print(f"Tiếp tục xem: {name}")
                else:
                    print("Danh sách xem tiếp đang trống.")

            elif choice == "4":
                name = input("Tên chương trình: ")
                finished = finish(shows, name)
                print(f"Đã xem xong {finished}.")

            elif choice == "5":
                print("Hẹn gặp lại trên FPT Play!")
                break

            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
