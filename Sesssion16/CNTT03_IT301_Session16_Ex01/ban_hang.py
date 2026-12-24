
"""Bán hàng và thống kê món trong ca của quầy Phúc Long."""


def make_menu():
    """Có sẵn. Mã món -> (tên món, giá đồng)."""
    return {"TS01": ("Trà sữa Phúc Long", 55000), "TD02": ("Trà đào", 50000),
            "CF03": ("Cà phê sữa", 45000), "TV04": ("Trà vải", 50000), "MT05": ("Matcha đá xay", 65000)}


def money(amount):
    """Có sẵn. Số tiền có dấu chấm ngăn cách hàng nghìn."""
    return f"{amount:,}".replace(",", ".")


def sell(menu, sales, code_text, qty_text):
    """Ghi một lần bán; trả (tên món, tổng số ly của món trong ca)."""
    # Chuẩn hóa mã món
    code = code_text.strip().upper()

    # Kiểm tra mã món
    if code not in menu:
        raise ValueError(f"Không có món {code}")

    # Kiểm tra số ly
    try:
        qty = int(qty_text)
    except (ValueError, TypeError):
        raise ValueError("Số ly phải từ 1 đến 20")

    # Không chấp nhận số thập phân, chữ hoặc số ngoài khoảng
    if str(qty) != qty_text.strip() or qty < 1 or qty > 20:
        raise ValueError("Số ly phải từ 1 đến 20")

    # Cộng dồn số ly vào dict
    sales[code] = sales.get(code, 0) + qty

    name = menu[code][0]
    return name, sales[code]


def shift_report(menu, sales):
    """Các dòng thống kê: mỗi món đã bán (theo thứ tự thực đơn) và dòng tổng doanh thu."""
    lines = []
    total_revenue = 0

    # Duyệt thực đơn theo thứ tự
    for code, (name, price) in menu.items():
        qty = sales.get(code, 0)

        if qty > 0:
            revenue = qty * price
            total_revenue += revenue
            lines.append(f"{code} | {name} | {qty} ly | {money(revenue)}đ")

    lines.append(f"Tổng doanh thu: {money(total_revenue)}đ")
    return lines


def best_sellers(menu, sales):
    """Tên các món bán nhiều ly nhất (bằng nhau thì liệt kê hết, theo thứ tự thực đơn) và số ly."""
    if not sales:
        raise ValueError("Ca này chưa bán món nào")

    max_qty = max(sales.values())

    # Lấy tất cả món có số ly bằng mức cao nhất
    result = []
    for code, (name, price) in menu.items():
        if sales.get(code, 0) == max_qty:
            result.append((name, max_qty))

    return result
