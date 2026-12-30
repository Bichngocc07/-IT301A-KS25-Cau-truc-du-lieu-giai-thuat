
"""Bảng kê bưu phẩm trong ngày của Viettel Post: trộn danh sách đã xếp của nhiều bưu cục thành một bảng kê."""


def make_offices():
    """Có sẵn. Dữ liệu mẫu: list các cặp (tên bưu cục, list (giờ nhận, mã bưu phẩm) đã xếp theo giờ)."""
    return [("Cầu Giấy", [("07:10", "VP1001"), ("08:40", "VP1004"), ("10:05", "VP1007")]),
            ("Hà Đông", [("07:10", "VP1002"), ("09:00", "VP1005")]),
            ("Long Biên", [("06:55", "VP1003"), ("08:40", "VP1006"), ("11:30", "VP1008")])]


def check_time(text):
    """Có sẵn. Giờ dạng HH:MM từ 06:00 đến 21:00; sai thì ValueError."""
    t = text.strip()
    if not (len(t) == 5 and t[2] == ":" and t[:2].isdigit() and t[3:].isdigit()) or int(t[3:]) > 59 \
            or not "06:00" <= t <= "21:00":
        raise ValueError("Giờ phải có dạng HH:MM từ 06:00 đến 21:00")
    return t


def add_parcel(offices, office_text, code, time_text):
    """Thêm bưu phẩm vào cuối bưu cục thứ office_text (đếm từ 1); trả (mã, tên bưu cục)."""
    try:
        office_no = int(office_text)
    except (ValueError, TypeError):
        raise ValueError("Bưu cục phải từ 1 đến %d" % len(offices))

    if office_no < 1 or office_no > len(offices):
        raise ValueError("Bưu cục phải từ 1 đến %d" % len(offices))

    code = code.strip().upper()

    if (len(code) != 6 or code[:2] != "VP" or not code[2:].isdigit()):
        raise ValueError("Mã bưu phẩm phải có dạng VP và 4 chữ số")

    for name, parcels in offices:
        for time, old_code in parcels:
            if old_code.upper() == code:
                raise ValueError("Mã bưu phẩm đã có: %s" % code)

    time = check_time(time_text)

    name, parcels = offices[office_no - 1]

    if parcels and time < parcels[-1][0]:
        raise ValueError(
            "Giờ nhận không được sớm hơn bưu phẩm cuối của bưu cục (%s)"
            % parcels[-1][0]
        )

    parcels.append((time, code))
    return code, name


def merge_two(left, right):
    """Trộn hai list đã xếp theo giờ thành list MỚI; cùng giờ lấy left trước; trả (list, số phép so sánh)."""
    result = []
    i = 0
    j = 0
    comparisons = 0

    while i < len(left) and j < len(right):
        comparisons += 1

        if left[i][0] <= right[j][0]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result, comparisons


def merge_all(offices):
    """Bảng kê chung: trộn lần lượt từng bưu cục vào kết quả; trả (list MỚI, tổng số phép so sánh)."""
    result = []
    total_comparisons = 0

    for name, parcels in offices:
        result, comparisons = merge_two(result, parcels)
        total_comparisons += comparisons

    return result, total_comparisons


def in_window(offices, start_text, end_text):
    """Các bưu phẩm của bảng kê chung có giờ nhận từ start đến end (tính cả hai đầu)."""
    start = check_time(start_text)
    end = check_time(end_text)

    if start > end:
        raise ValueError("Giờ bắt đầu không được muộn hơn giờ kết thúc")

    rows, comparisons = merge_all(offices)

    result = []
    for time, code in rows:
        if start <= time <= end:
            result.append((time, code))

    return result
