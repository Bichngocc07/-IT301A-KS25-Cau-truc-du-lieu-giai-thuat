
"""Kiểm tra dấu ngoặc trong mẫu tin nhắn gửi khách hàng Tiki."""


def matches(open_ch, close_ch):
    # True nếu dấu mở và dấu đóng là một cặp đúng.
    return (
        (open_ch == "(" and close_ch == ")")
        or (open_ch == "[" and close_ch == "]")
        or (open_ch == "{" and close_ch == "}")
    )


def is_balanced(template):
    # Kiểm tra dấu ngoặc bằng ngăn xếp.
    stack = []

    for ch in template:
        if ch in "([{":
            # Gặp dấu mở thì đưa vào ngăn xếp.
            stack.append(ch)

        elif ch in ")]}":
            # Nếu ngăn xếp rỗng thì dấu đóng bị thừa.
            if not stack:
                return False

            # Lấy dấu mở gần nhất ra để kiểm tra.
            top = stack.pop()

            # Nếu không đúng cặp thì trả về False.
            if not matches(top, ch):
                return False

    # Nếu còn dấu mở chưa đóng thì không hợp lệ.
    return len(stack) == 0


if __name__ == "__main__":
    templates = [
        "Chào {ten}, đơn [{ma_don}] đã giao (dự kiến {ngay}).",
        "Mã {ma_giam] giảm 10%",
        "Đơn (dự kiến {ngay}",
        "Hoàn tiền) cho đơn {ma_don}",
        "Không có ngoặc",
    ]

    for t in templates:
        print("Hợp lệ" if is_balanced(t) else "Sai ngoặc", "|", t)
