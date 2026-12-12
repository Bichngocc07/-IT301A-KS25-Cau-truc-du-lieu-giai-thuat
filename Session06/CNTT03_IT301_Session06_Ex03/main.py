
"""Chương trình menu dòng lệnh đơn thuốc online Pharmacity. Chạy: python main.py"""

from don_thuoc import (
    make_orders,
    money,
    add_order,
    cancel_order,
    drop_cancelled,
    merge_duplicates,
    reverse_in_place
)


def show_menu():
    """In menu chính."""
    print()
    print("===== PHARMACITY - ĐƠN ONLINE TRONG NGÀY =====")
    print("1. Xem danh sách đơn")
    print("2. Nhận đơn")
    print("3. Hủy đơn")
    print("4. Dọn danh sách")
    print("5. Thoát")


def show_orders(orders):
    """Hiển thị danh sách đơn hàng."""
    if not orders:
        print("Chưa có đơn nào.")
        return

    for i, order in enumerate(orders, start=1):
        code, status, amount = order
        print(f"{i}. {code} | {status} | {money(amount)}")

    print(f"Tổng: {len(orders)} đơn")


def clean_menu(orders):
    """Menu phụ dọn danh sách đơn hàng."""
    print("1. Bỏ đơn hủy  2. Gộp đơn trùng liền nhau  3. Đảo thứ tự")

    choice = input("Chọn thao tác: ").strip()

    try:
        if choice == "1":
            removed = drop_cancelled(orders)
            print(f"Đã bỏ {removed} đơn hủy. Còn {len(orders)} đơn.")

        elif choice == "2":
            merged = merge_duplicates(orders)
            print(f"Đã gộp {merged} đơn trùng. Còn {len(orders)} đơn.")

        elif choice == "3":
            reverse_in_place(orders)
            print("Đã đảo thứ tự danh sách.")

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.")

    except ValueError as error:
        print(f"Lỗi: {error}")


def main():
    """Vòng lặp menu chính."""
    orders = make_orders()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        try:
            if choice == "1":
                show_orders(orders)

            elif choice == "2":
                code = input("Mã đơn: ").strip()
                amount_text = input("Số tiền: ").strip()

                try:
                    amount = int(amount_text)
                except ValueError:
                    raise ValueError("Số tiền phải là số nguyên dương")

                add_order(orders, code, amount)
                print("Đã nhận đơn.")

            elif choice == "3":
                code = input("Mã đơn: ").strip()
                count = cancel_order(orders, code)
                print(f"Đã hủy {count} đơn.")

            elif choice == "4":
                clean_menu(orders)

            elif choice == "5":
                print("Chúc quý khách một ngày tốt lành!")
                break

            else:
                print(
                    "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
                )

        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
