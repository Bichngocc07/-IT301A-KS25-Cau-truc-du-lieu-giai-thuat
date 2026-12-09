
"""Chương trình menu dòng lệnh tiết kiệm tích lũy Techcombank.
Chạy: python main.py
"""

from tiet_kiem import (
    money,
    parse_money,
    parse_rate,
    balance_after,
    months_to_reach,
    yearly_table
)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TECHCOMBANK - TIẾT KIỆM TÍCH LŨY =====")
    print("1. Nhập tiền gửi và lãi suất")
    print("2. Số dư sau n tháng")
    print("3. Số tháng để đạt mục tiêu")
    print("4. Bảng số dư cuối mỗi năm")
    print("5. Thoát")


def read_count(prompt, low, high, message):
    """Đọc một số nguyên từ low đến high; sai báo ValueError(message)."""
    text = input(prompt).strip()

    if not text.isdigit():
        raise ValueError(message)

    value = int(text)

    if not low <= value <= high:
        raise ValueError(message)

    return value


def main():
    """Vòng lặp menu. Chức năng 2-4 cần nhập thông tin ở chức năng 1 trước."""
    principal = None
    rate_bp = None

    while True:
        show_menu()

        try:
            choice = input("Chọn chức năng: ").strip()

            if choice == "1":
                principal = parse_money(input("Nhập tiền gửi: "))
                rate_bp = parse_rate(input("Nhập lãi suất (%/năm): "))

                print("Đã lưu tiền gửi:", money(principal))
                print("Đã lưu lãi suất:", f"{rate_bp / 100:.2f}%/năm")

            elif choice in ("2", "3", "4"):
                if principal is None or rate_bp is None:
                    print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
                    continue

                if choice == "2":
                    months = read_count(
                        "Nhập số tháng (1-600): ",
                        1,
                        600,
                        "Số tháng phải từ 1 đến 600"
                    )

                    result = balance_after(principal, rate_bp, months)
                    print("Số dư sau", months, "tháng:", money(result))

                elif choice == "3":
                    target = parse_money(input("Nhập số tiền mục tiêu: "))

                    months = months_to_reach(
                        principal,
                        rate_bp,
                        target
                    )

                    print(f"Cần {months} tháng để đạt {money(target)}.")

                elif choice == "4":
                    years = read_count(
                        "Nhập số năm (1-50): ",
                        1,
                        50,
                        "Số năm phải từ 1 đến 50"
                    )

                    results = yearly_table(principal, rate_bp, years)

                    def print_table(table, year=1):
                        if year > len(table):
                            return

                        print(f"Năm {year}: {money(table[year - 1])}")
                        print_table(table, year + 1)

                    print_table(results)

            elif choice == "5":
                print("Cảm ơn bạn đã sử dụng Techcombank!")
                break

            else:
                raise ValueError("Lựa chọn phải từ 1 đến 5")

        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
