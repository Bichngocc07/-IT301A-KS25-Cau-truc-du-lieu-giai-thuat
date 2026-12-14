
"""Lịch sử nghe nhạc: danh sách liên kết đôi có head, tail, size."""


class Node:
    def __init__(self, value):
        self.value = value
        self.prev = None
        self.next = None


class History:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def add_last(self, code):
        # Ghi bài vừa nghe vào cuối lịch sử
        node = Node(code)

        if self.tail is None:
            self.head = node
            self.tail = node
        else:
            node.prev = self.tail
            self.tail.next = node
            self.tail = node

        self.size += 1

    def remove_first(self):
        # Kiểm tra lịch sử rỗng
        if self.head is None:
            raise IndexError("lịch sử nghe đang trống")

        # Lưu mã bài cần bỏ
        code = self.head.value

        # Dời head sang node tiếp theo
        self.head = self.head.next

        if self.head is None:
            # Trường hợp xóa node duy nhất
            self.tail = None
        else:
            # Xóa liên kết ngược về node đã bỏ
            self.head.prev = None

        self.size -= 1
        return code

    def to_text(self):
        parts = []
        current = self.head

        while current is not None:
            parts.append(current.value)
            current = current.next

        return " -> ".join(parts + ["None"])

    def to_text_backward(self):
        parts = []
        current = self.tail

        while current is not None:
            parts.append(current.value)
            current = current.prev

        return " -> ".join(parts + ["None"])


history = History()

for code in ["ZM001", "ZM002", "ZM003", "ZM004"]:
    history.add_last(code)

print("Từ cũ đến mới:", history.to_text())
print("Từ mới về cũ:", history.to_text_backward())

# Lịch sử chỉ giữ 3 bài gần nhất
print("Bỏ bài cũ nhất:", history.remove_first())
print("Từ mới về cũ:", history.to_text_backward())
print("Bài đứng trước bài cũ nhất:", history.head.prev)

# Lịch sử chỉ có một bài rồi bị xóa hết
single = History()
single.add_last("ZM010")
single.remove_first()

print("Bài mới nhất sau khi xóa hết:", single.tail)
