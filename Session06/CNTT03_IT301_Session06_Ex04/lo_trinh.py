
"""Nghiệp vụ lộ trình giao hàng trong ngày của một tài xế Ahamove.

Lộ trình là list tên các điểm dừng theo thứ tự đi. Điểm dừng đánh số từ 1 khi giao tiếp với tài xế.
Các thao tác tự dịch phần tử bằng vòng lặp và đếm số lần dịch, không dùng insert, pop(i), reverse, [::-1], reversed.
"""

SAMPLE = ["Kho Quận 1", "Chợ Bến Thành", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]


def make_route():
    """Có sẵn. Trả về bản sao lộ trình mẫu."""
    return SAMPLE[:]


def check_name(name):
    """Có sẵn. Tên điểm dừng đã bỏ khoảng trắng hai đầu; rỗng hoặc dài quá 40 ký tự báo ValueError."""
    name = name.strip()
    if not name or len(name) > 40:
        raise ValueError("Tên điểm dừng phải có từ 1 đến 40 ký tự")
    return name


def insert_stop(route, pos, name):
    """Chèn điểm dừng vào vị trí pos, trả về số điểm phải dịch sang phải."""
    n = len(route)

    if pos < 1 or pos > n + 1:
        raise ValueError(f"Vị trí phải từ 1 đến {n + 1}")

    name = check_name(name)

    # Thêm một ô trống ở cuối danh sách
    route.append("")

    # Dịch các điểm từ cuối về vị trí cần chèn
    shifts = 0
    i = n
    while i >= pos:
        route[i] = route[i - 1]
        shifts += 1
        i -= 1

    route[pos - 1] = name

    return shifts


def remove_stop(route, pos):
    """Xóa điểm dừng, trả về (tên điểm đã xóa, số điểm phải dịch sang trái)."""
    n = len(route)

    if pos < 1 or pos > n:
        raise ValueError(f"Vị trí phải từ 1 đến {n}")

    # Lưu tên điểm cần xóa
    removed_name = route[pos - 1]

    # Dịch các điểm phía sau sang trái
    shifts = 0
    i = pos - 1
    while i < n - 1:
        route[i] = route[i + 1]
        shifts += 1
        i += 1

    # Bỏ ô cuối sau khi dịch
    route.pop()

    return removed_name, shifts


def reverse_range(route, i, j):
    """Đảo ngược đoạn route[i..j] tại chỗ bằng hai chỉ số; trả về số lần đổi chỗ."""
    swaps = 0

    while i < j:
        route[i], route[j] = route[j], route[i]
        swaps += 1
        i += 1
        j -= 1

    return swaps


def reverse_route(route):
    """Đảo ngược cả lộ trình tại chỗ, trả về số lần đổi chỗ."""
    return reverse_range(route, 0, len(route) - 1)


def rotate_route(route, k):
    """Xoay lộ trình để bắt đầu từ điểm dừng thứ k bằng ba lần đảo."""
    n = len(route)

    if k < 1 or k > n:
        raise ValueError(f"Vị trí phải từ 1 đến {n}")

    # k = 1: lộ trình đã đúng thứ tự, không cần đổi chỗ
    if k == 1:
        return 0

    # Bước 1: Đảo đoạn trước vị trí k
    swaps = reverse_range(route, 0, k - 2)

    # Bước 2: Đảo đoạn từ vị trí k đến cuối
    swaps += reverse_range(route, k - 1, n - 1)

    # Bước 3: Đảo toàn bộ lộ trình
    swaps += reverse_range(route, 0, n - 1)

    return swaps
