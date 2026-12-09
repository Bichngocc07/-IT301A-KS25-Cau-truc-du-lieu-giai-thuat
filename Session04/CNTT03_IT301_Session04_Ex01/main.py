
"""Chương trình menu dòng lệnh thẻ thành viên Highlands Coffee.
Chạy: python main.py
"""

from tich_diem import (
    make_bills, money, total_points,
    count_big, largest, add_bill, tier
)


def show_menu():
    """In menu chính."""
    print()
    print("===== HIGHLANDS COFFEE - THẺ THÀNH VIÊN =====")
    print("1. Xem lịch sử và điểm")
    print("2. Thêm hóa đơn")
    print("3. Đếm hóa đơn lớn")
    print("4. Hóa đơn lớn nhất")
    print("5. Thoát")


def show_history(bills):
    """Hiển thị lịch sử hóa đơn và điểm."""
    if len(bills) == 0:
        print("Chưa có hóa đơn nào.")
        return

    for i, bill in enumerate(bills, start=1):
        print(f"{i}. {money(bill)}")

    points = total_points(bills)
    print(f"Điểm: {points} - Hạng: {tier(points)}")


def count_menu(bills):
    """Nhập ngưỡng và đếm hóa đơn lớn."""
    threshold_text = input("Nhập ngưỡng: ")

    try:
        threshold = int(threshold_text)

        if str(threshold) != threshold_text.strip() or threshold <= 0:
            raise ValueError

    except ValueError:
        print("Lỗi: Ngưỡng phải là số nguyên dương")
        return

    result = count_big(bills, threshold)
    print(
        f"Có {result} hóa đơn từ {money(threshold)} trở lên."
    )


def main():
    """Vòng lặp menu chính."""
    bills = make_bills()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_history(bills)

        elif choice == "2":
            amount_text = input("Nhập số tiền hóa đơn: ")

            try:
                amount = add_bill(bills, amount_text)
                points = total_points(bills)

                print(
                    f"Đã thêm hóa đơn {money(amount)}. "
                    f"Điểm mới: {points}."
                )

            except ValueError:
                print(
                    "Lỗi: Số tiền phải là số nguyên từ "
                    "1.000 đến 5.000.000"
                )

        elif choice == "3":
            count_menu(bills)

        elif choice == "4":
            result = largest(bills)

            if result is None:
                print("Chưa có hóa đơn nào.")
            else:
                print(f"Hóa đơn lớn nhất: {money(result)}")

        elif choice == "5":
            print("Cảm ơn quý khách. Hẹn gặp lại!")
            break

        else:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()
