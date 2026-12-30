
def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    offices = make_offices()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        try:
            if choice == "1":
                for i, office in enumerate(offices, 1):
                    name = office[0]
                    parcels = office[1]
                    print("%d. %s: %d bưu phẩm" %
                          (i, name, len(parcels)))

            elif choice == "2":
                office_no = input("Bưu cục số: ").strip()
                code = input("Mã bưu phẩm: ").strip()
                time = input("Giờ nhận (HH:MM): ").strip()

                code, name = add_parcel(
                    offices, office_no, code, time
                )

                print("Đã nhận %s tại bưu cục %s" % (code, name))

            elif choice == "3":
                rows, comparisons = merge_all(offices)
                show_rows(rows)
                print("Tổng %d bưu phẩm, %d phép so sánh" %
                      (len(rows), comparisons))

            elif choice == "4":
                start = input("Giờ bắt đầu (HH:MM): ").strip()
                end = input("Giờ kết thúc (HH:MM): ").strip()

                rows = in_window(offices, start, end)

                if rows:
                    show_rows(rows)
                else:
                    print("Không có bưu phẩm trong khung giờ này")

            elif choice == "5":
                break

            else:
                print("Lựa chọn không hợp lệ")

        except ValueError as error:
            print("Lỗi:", error)


if __name__ == "__main__":
    main()
