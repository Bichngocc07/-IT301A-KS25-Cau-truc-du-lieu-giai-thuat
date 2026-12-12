
"""Nghiệp vụ danh sách đơn đặt thuốc online trong ngày của Pharmacity.

Mỗi đơn là một list [mã đơn, trạng thái "MOI" hoặc "HUY", số tiền].
Các thao tác dọn danh sách làm tại chỗ, một lượt duyệt.
"""

SAMPLE = [
    ["PC1001", "MOI", 120000],
    ["PC1002", "HUY", 45000],
    ["PC1003", "MOI", 89000],
    ["PC1003", "MOI", 89000],
    ["PC1004", "HUY", 230000],
    ["PC1005", "MOI", 56000],
    ["PC1005", "MOI", 56000],
    ["PC1005", "MOI", 56000],
    ["PC1006", "MOI", 310000],
]


def make_orders():
    """Có sẵn. Trả về bản sao danh sách mẫu."""
    return [o[:] for o in SAMPLE]


def money(amount):
    """Có sẵn. Định dạng tiền."""
    return f"{amount:,}".replace(",", ".") + "đ"


def add_order(orders, code, amount_text):
    """Thêm đơn mới vào cuối danh sách."""
    # Chuẩn hóa mã đơn
    if not isinstance(code, str):
        raise ValueError("Mã đơn phải có dạng PC và 4 chữ số")

    code = code.strip().upper()

    if (len(code) != 6 or code[:2] != "PC"
            or not code[2:].isdigit()):
        raise ValueError("Mã đơn phải có dạng PC và 4 chữ số")

    # Kiểm tra số tiền
    if not isinstance(amount_text, str):
        raise ValueError("Số tiền phải là số nguyên dương")

    amount_text = amount_text.strip()

    if not amount_text.isdigit() or int(amount_text) <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")

    amount = int(amount_text)

    orders.append([code, "MOI", amount])


def cancel_order(orders, code):
    """Hủy tất cả đơn đang chờ có mã tương ứng."""
    if not isinstance(code, str):
        raise ValueError("Mã đơn phải có dạng PC và 4 chữ số")

    code = code.strip().upper()

    if (len(code) != 6 or code[:2] != "PC"
            or not code[2:].isdigit()):
        raise ValueError("Mã đơn phải có dạng PC và 4 chữ số")

    count = 0

    for order in orders:
        if order[0] == code and order[1] == "MOI":
            order[1] = "HUY"
            count += 1

    if count == 0:
        raise ValueError(f"Không có đơn {code} đang chờ")

    return count


def compact(orders):
    """Dồn đơn MOI lên đầu, đơn HUY về cuối tại chỗ."""
    write = 0
    assignments = 0

    # Duyệt danh sách một lượt
    for read in range(len(orders)):
        if orders[read][1] == "MOI":
            if write != read:
                # Đổi chỗ đơn MOI với đơn HUY phía trước
                orders[write], orders[read] = (
                    orders[read], orders[write]
                )
                assignments += 2

            write += 1

    return write, assignments


def drop_cancelled(orders):
    """Bỏ tất cả đơn HUY khỏi danh sách tại chỗ."""
    keep, _ = compact(orders)

    removed = len(orders) - keep

    # Chỉ cắt phần đuôi một lần
    del orders[keep:]

    return removed


def merge_duplicates(orders):
    """Gộp các đơn trùng mã đứng liền nhau, giữ đơn đầu tiên."""
    if not orders:
        return 0

    write = 1

    # Duyệt từ phần tử thứ hai
    for read in range(1, len(orders)):
        if orders[read][0] != orders[write - 1][0]:
            if write != read:
                orders[write] = orders[read]

            write += 1

    removed = len(orders) - write

    # Cắt phần dư một lần
    del orders[write:]

    return removed


def reverse_in_place(orders):
    """Đảo danh sách tại chỗ bằng hai chỉ số."""
    left = 0
    right = len(orders) - 1

    while left < right:
        # Đổi chỗ hai phần tử ở hai đầu
        orders[left], orders[right] = (
            orders[right], orders[left]
        )

        left += 1
        right -= 1
