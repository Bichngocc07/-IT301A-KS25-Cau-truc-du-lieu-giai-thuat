
# Phân tích lỗi: đếm và tìm bài hát trong danh sách phát

## 1. Chạy tay count() trên danh sách bốn bài

Danh sách: ZM001 -> ZM002 -> ZM003 -> ZM004 -> None

| Vòng lặp | current trước vòng | total sau vòng | current sau vòng |
|---|---|---|---|
| 1 | ZM001 | 1 | ZM002 |
| 2 | ZM002 | 2 | ZM003 |
| 3 | ZM003 | 3 | ZM004 |

Vòng lặp dừng khi current ở node ZM004 vì current.next bằng None. Node ZM004 chưa được đếm nên kết quả thiếu một bài.

## 2. Điều kiện đúng của vòng while trong count

Đổi thành:

while current is not None:

Điều kiện này giúp duyệt và đếm cả node cuối cùng.

## 3. Vì sao empty.count() báo AttributeError? Sau khi sửa còn lỗi không?

Danh sách rỗng có head = None nên current = None. Điều kiện cũ current.next is not None cố truy cập thuộc tính next của None nên gây lỗi AttributeError.

Sau khi sửa thành current is not None, vòng lặp không chạy và hàm trả về 0. Không còn lỗi.

## 4. Trong find, biến nào bị dời đi? Sau find("ZM003"), head trỏ tới node nào?

Biến self.head bị dời đi do lệnh:

self.head = self.head.next

Sau khi gọi find("ZM003"), head trỏ tới node ZM003.

## 5. Các node ZM001, ZM002 còn trong bộ nhớ không? Còn đi tới được không?

Các node ZM001 và ZM002 có thể vẫn còn trong bộ nhớ nếu chưa được giải phóng, nhưng không còn đường liên kết từ head để truy cập đến chúng.

## 6. Vì sao find("ZM999") trả về 2? Khi không tìm thấy phải trả về gì?

Vì head đã bị thay đổi và đang trỏ tới ZM003. Hàm duyệt ZM003 và ZM004, sau đó position tăng lên 2 rồi trả về 2.

Khi không tìm thấy bài hát, hàm phải trả về None.

## 7. Vòng lặp của find viết lại với biến current

```python
def find(self, code):
    position = 0
    current = self.head

    while current is not None:
        if current.value == code:
            return position

        current = current.next
        position += 1

    return None
```

Sử dụng current để duyệt danh sách, không thay đổi self.head.

## 8. Big-O thời gian của count và find, kèm lý do

| Phương thức | Big-O | Lý do |
|---|---|---|
| count() | O(n) | Phải duyệt tất cả n node để đếm. |
| find() | O(n) | Trường hợp xấu nhất phải duyệt hết n node để tìm hoặc kết luận không có. |

Kết luận: Cả hai phương thức đều có độ phức tạp O(n). Sử dụng biến current để duyệt giúp giữ nguyên head và không làm thay đổi danh sách.
