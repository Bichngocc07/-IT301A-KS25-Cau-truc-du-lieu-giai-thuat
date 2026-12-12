
"""Nghiệp vụ sơ đồ ghế một phòng chiếu CGV Vincom Bà Triệu.

Phòng chiếu là list các hàng; mỗi hàng là list các ô "." (trống)
hoặc "X" (đã đặt). Hàng đặt tên A, B, C...; ghế đánh số từ 1.
"""

BOOKED = ["A3", "A4", "C5", "C6", "C7", "E1"]


def make_hall(rows, cols):
    """Tạo phòng chiếu, mỗi hàng là một list riêng."""
    if (type(rows) is not int or type(cols) is not int
            or not 1 <= rows <= 26 or not 1 <= cols <= 30):
        raise ValueError("Kích thước phòng không hợp lệ")

    return [["." for _ in range(cols)] for _ in range(rows)]


def make_sample_hall():
    """Tạo phòng 5 hàng x 10 ghế với các ghế đã đặt."""
    hall = make_hall(5, 10)
    for seat in BOOKED:
        book(hall, seat)
    return hall


def render(hall):
    """Vẽ sơ đồ phòng chiếu."""
    lines = [f"{chr(65 + r)}  " + " ".join(row)
             for r, row in enumerate(hall)]
    return "\n".join(
        lines + ["   " + "MÀN HÌNH".center(2 * len(hall[0]) - 1, "=")]
    )


def parse_seat(hall, text):
    """Chuyển tên ghế thành chỉ số hàng và cột."""
    if not isinstance(text, str):
        raise ValueError("Ghế không hợp lệ")

    seat = text.strip().upper()

    # Tên ghế phải gồm một chữ cái và phần số nguyên
    if len(seat) < 2 or not seat[0].isalpha() or not seat[1:].isdigit():
        raise ValueError("Ghế không hợp lệ")

    row_index = ord(seat[0]) - ord("A")
    col_index = int(seat[1:]) - 1

    # Kiểm tra vị trí có nằm trong phòng không
    if (not 0 <= row_index < len(hall)
            or not 0 <= col_index < len(hall[0])):
        raise ValueError("Ghế ngoài phòng chiếu")

    return row_index, col_index


def book(hall, text):
    """Đặt ghế."""
    row_index, col_index = parse_seat(hall, text)

    seat = f"{chr(65 + row_index)}{col_index + 1}"

    if hall[row_index][col_index] == "X":
        raise ValueError(f"Ghế {seat} đã có người đặt")

    hall[row_index][col_index] = "X"
    return seat


def cancel(hall, text):
    """Hủy đặt ghế."""
    row_index, col_index = parse_seat(hall, text)

    seat = f"{chr(65 + row_index)}{col_index + 1}"

    if hall[row_index][col_index] == ".":
        raise ValueError(f"Ghế {seat} chưa được đặt")

    hall[row_index][col_index] = "."
    return seat


def free_count(hall):
    """Đếm số ghế trống và tổng số ghế."""
    total = 0
    free = 0

    for row in hall:
        for seat in row:
            total += 1
            if seat == ".":
                free += 1

    return free, total


def find_block(hall, k):
    """Tìm khối k ghế trống liền nhau đầu tiên."""
    if type(k) is not int or not 1 <= k <= 10:
        raise ValueError("Số người phải là số nguyên từ 1 đến 10")

    for row_index, row in enumerate(hall):
        count = 0
        start = 0

        # Duyệt mỗi hàng đúng một lượt
        for col_index, seat in enumerate(row):
            if seat == ".":
                if count == 0:
                    start = col_index

                count += 1

                if count == k:
                    first = f"{chr(65 + row_index)}{start + 1}"
                    last = f"{chr(65 + row_index)}{col_index + 1}"
                    return first, last
            else:
                count = 0

    return None
