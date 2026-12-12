
"""Chương trình menu dòng lệnh lộ trình tài xế Ahamove. Chạy: python main.py"""
from lo_trinh import make_route, insert_stop, remove_stop, reverse_route, rotate_route


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AHAMOVE - LỘ TRÌNH HÔM NAY =====")
    print("1. Xem lộ trình")
    print("2. Chèn điểm dừng")
    print("3. Xóa điểm dừng")
    print("4. Sắp lại lộ trình")
    print("5. Thoát")


def read_pos(prompt):
    """Đọc vị trí là số nguyên; không phải số nguyên báo ValueError("Vị trí phải là số nguyên")."""
    try:
        return int(input(prompt))
    except ValueError:
        raise ValueError("Vị trí phải là số nguyên")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in 'Lỗi: <thông báo>'."""
    route = make_route()

    while True:
        show_menu()
        choice = input("Chọn chức năng: ").strip()

        try:
            if choice == "1":
                if not route:
                    print("Lộ trình chưa có điểm dừng.")
                else:
                    result = []
                    for i in range(len(route)):
                        result.append(f"{i + 1}. {route[i]}")
                    print(" -> ".join(result))

            elif choice == "2":
                pos = read_pos("Nhập vị trí cần chèn: ")
                name = input("Nhập tên điểm dừng: ")
                shifted = insert_stop(route, pos, name)
                print(f"Đã chèn vào vị trí {pos} (dịch {shifted} điểm).")

            elif choice == "3":
                pos = read_pos("Nhập vị trí cần xóa: ")
                name, shifted = remove_stop(route, pos)
                print(f"Đã xóa {name} (dịch {shifted} điểm).")

            elif choice == "4":
                print("\n===== SẮP LẠI LỘ TRÌNH =====")
                print("1. Đảo ngược lộ trình")
                print("2. Xoay lộ trình từ điểm k")
                sub_choice = input("Chọn chức năng: ").strip()

                if sub_choice == "1":
                    swaps = reverse_route(route)
                    print(f"Đã đảo ngược lộ trình ({swaps} lần đổi chỗ).")

                elif sub_choice == "2":
                    pos = read_pos("Nhập vị trí k: ")
                    swaps = rotate_route(route, pos)
                    print(
                        f"Đã xoay lộ trình từ điểm {pos} "
                        f"({swaps} lần đổi chỗ)."
                    )

                else:
                    print("Lựa chọn không hợp lệ.")

            elif choice == "5":
                print("Chúc tài xế thượng lộ bình an!")
                break

            else:
                print("Lựa chọn không hợp lệ.")

        except ValueError as e:
            print(f"Lỗi: {e}")


if __name__ == "__main__":
    main()
