
"""Danh sách phát nhạc: danh sách liên kết đơn có head, tail, size."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class Playlist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def add_last(self, code):
        # Thêm bài vào cuối danh sách
        node = Node(code)

        if self.head is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = node

        self.size += 1

    def to_text(self):
        parts = []
        current = self.head

        while current is not None:
            parts.append(current.value)
            current = current.next

        return " -> ".join(parts + ["None"])

    def remove_first(self):
        # Danh sách rỗng thì báo lỗi
        if self.head is None:
            raise IndexError("danh sách phát đang trống")

        # Lưu mã bài cần xóa
        code = self.head.value

        # Dời head sang node tiếp theo
        self.head = self.head.next

        # Nếu danh sách đã hết, cập nhật tail
        if self.head is None:
            self.tail = None

        # Giảm số lượng bài
        self.size -= 1

        return code

    def remove(self, code):
        # Danh sách rỗng
        if self.head is None:
            return False

        # Trường hợp cần xóa node đầu
        if self.head.value == code:
            self.head = self.head.next

            # Nếu danh sách hết node
            if self.head is None:
                self.tail = None

            self.size -= 1
            return True

        # Tìm node cần xóa bằng hai biến prev và current
        prev = self.head
        current = self.head.next

        while current is not None:
            if current.value == code:
                prev.next = current.next

                # Nếu xóa node cuối, cập nhật tail
                if current == self.tail:
                    self.tail = prev

                self.size -= 1
                return True

            prev = current
            current = current.next

        return False


if __name__ == "__main__":
    playlist = Playlist()

    for code in ["ZM001", "ZM002", "ZM003"]:
        playlist.add_last(code)

    # Bỏ bài cuối rồi thêm bài mới
    print("Bỏ ZM003:", playlist.remove("ZM003"))
    playlist.add_last("ZM004")

    print("Danh sách phát:", playlist.to_text())

    # Bỏ bài đang đứng đầu
    print("Bỏ ZM001:", playlist.remove("ZM001"))
    print("Danh sách phát:", playlist.to_text())

    # Phát lần lượt cho tới hết danh sách
    print("Phát xong:", playlist.remove_first())
    print("Phát xong:", playlist.remove_first())

    print("Số bài còn lại:", playlist.size)
    print("Bài cuối danh sách:", playlist.tail)

    # Gọi phát tiếp khi danh sách đã trống
    try:
        playlist.remove_first()
    except IndexError as e:
        print("Không phát được:", e)
