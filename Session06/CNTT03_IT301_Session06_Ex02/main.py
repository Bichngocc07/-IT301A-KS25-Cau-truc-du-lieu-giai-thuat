
"""Chương trình menu dòng lệnh sơ đồ ghế CGV. Chạy: python main.py"""

from ghe_cgv import (
    make_sample_hall,
    render,
    book,
    cancel,
    free_count,
    find_block
)


def show_menu():
    """In menu chính."""
    print()
    print("===== CGV VINCOM BÀ TRIỆU - PHÒNG 3 =====")
    print("1. Xem sơ đồ ghế")
    print("2. Đặt ghế")
    print("3. Hủy ghế")
    print("4. Tìm ghế ngồi cùng nhau")
    print("5. Thoát")


def main():
    """Vòng lặp menu chính."""
    hall = make_sample_hall()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        # Chức năng 1: Xem sơ đồ ghế
        if choice == "1":
            print(render(hall))
            free, total = free_count(hall)
            print(f"Còn trống {free}/{total} ghế")

        # Chức năng 2: Đặt ghế
        elif choice == "2":
            seat = input("Ghế (ví dụ C5): ")

            try:
                seat_name = book(hall, seat)
                print(f"Đã đặt ghế {seat_name}.")
            except ValueError as e:
                print(f"Lỗi: {e}")

        # Chức năng 3: Hủy ghế
        elif choice == "3":
            seat = input("Ghế cần hủy (ví dụ C5): ")

            try:
                seat_name = cancel(hall, seat)
                print(f"Đã hủy ghế {seat_name}.")
            except ValueError as e:
                print(f"Lỗi: {e}")

        # Chức năng 4: Tìm ghế ngồi cùng nhau
        elif choice == "4":
            text = input("Số người: ")

            try:
                # Chỉ chấp nhận số nguyên
                if not text.strip().isdigit():
                    raise ValueError(
                        "Số người phải là số nguyên từ 1 đến 10"
                    )

                k = int(text)

                if not 1 <= k <= 10:
                    raise ValueError(
                        "Số người phải là số nguyên từ 1 đến 10"
                    )

                result = find_block(hall, k)

                if result is None:
                    print("Không còn đủ ghế liền nhau.")
                else:
                    first, last = result
                    print(f"Gợi ý: {first} đến {last}")

            except ValueError as e:
                print(f"Lỗi: {e}")

        # Chức năng 5: Thoát
        elif choice == "5":
            break

        # Lựa chọn không hợp lệ
        else:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()
