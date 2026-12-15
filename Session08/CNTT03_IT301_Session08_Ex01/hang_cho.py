
"""Nghiệp vụ hàng chờ nhận hàng tại bưu cục Viettel Post.

Hàng chờ là danh sách liên kết đơn có head (khách được gọi tiếp theo) và tail (khách vừa lấy số).
Mỗi node giữ một số thứ tự dạng "VP001". Không dùng list Python để lưu hàng chờ.
"""

EMPTY_MESSAGE = "danh sách rỗng, không có phần tử để lấy"


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class WaitingLine:
    """Danh sách liên kết đơn có head, tail; issued là số lượt đã cấp số."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.issued = 0

    def to_text(self):
        """Có sẵn. Chuỗi dạng "VP001 -> VP002 -> None"."""
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        return " -> ".join(parts + ["None"])

    def add_last(self, value):
        """Thêm value vào cuối danh sách."""
        node = Node(value)

        if self.head is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = node

    def remove_first(self):
        """Lấy và trả về giá trị ở head."""
        if self.head is None:
            raise IndexError(EMPTY_MESSAGE)

        value = self.head.value
        self.head = self.head.next

        if self.head is None:
            self.tail = None

        return value

    def count(self):
        """Đếm số node trong danh sách."""
        total = 0
        current = self.head

        while current is not None:
            total += 1
            current = current.next

        return total

    def find(self, value):
        """Tìm vị trí bắt đầu từ 0."""
        current = self.head
        index = 0

        while current is not None:
            if current.value == value:
                return index

            current = current.next
            index += 1

        return None

    def remove(self, value):
        """Xóa node đầu tiên có giá trị cần tìm."""
        if self.head is None:
            return False

        if self.head.value == value:
            self.remove_first()
            return True

        previous = self.head
        current = self.head.next

        while current is not None:
            if current.value == value:
                previous.next = current.next

                if current == self.tail:
                    self.tail = previous

                return True

            previous = current
            current = current.next

        return False


def take_ticket(line):
    """Cấp số mới, thêm vào cuối hàng chờ."""
    line.issued += 1
    code = f"VP{line.issued:03d}"
    line.add_last(code)
    return code


def make_line():
    """Có sẵn. Hàng chờ mẫu: đã cấp VP001 đến VP004."""
    line = WaitingLine()
    for _ in range(4):
        take_ticket(line)
    return line


def normalize(text):
    """Chuẩn hóa và kiểm tra số thứ tự."""
    code = text.strip().upper()

    if len(code) != 5 or not code.startswith("VP") or not code[2:].isdigit():
        raise ValueError("Số thứ tự phải có dạng VP và 3 chữ số")

    return code


def call_next(line):
    """Gọi khách đầu hàng."""
    return line.remove_first()


def position(line, text):
    """Trả về vị trí bắt đầu từ 1."""
    code = normalize(text)
    index = line.find(code)

    if index is None:
        raise ValueError(f"Không có số {code} trong hàng chờ")

    return index + 1


def leave(line, text):
    """Xóa khách khỏi hàng chờ."""
    code = normalize(text)

    if not line.remove(code):
        raise ValueError(f"Không có số {code} trong hàng chờ")

    return code
