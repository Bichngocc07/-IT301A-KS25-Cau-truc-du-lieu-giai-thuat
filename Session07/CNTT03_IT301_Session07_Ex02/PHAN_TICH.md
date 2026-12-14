# Phân tích lỗi: danh sách phát Zing MP3

## 1. Danh sách sau từng lệnh add_last (mã hiện tại)

| Sau lệnh | Các node từ head | tail đang trỏ tới |
|---|---|---|
| `add_last("ZM001")` | ZM001 → None | ZM001 |
| `add_last("ZM002")` | ZM001 → ZM002 → None | ZM001 |
| `add_last("ZM003")` | ZM001 → ZM003 → None | ZM001 |

## 2. Vì sao ZM002 biến mất?
Vì tail vẫn trỏ đến ZM001. Khi thêm ZM003, lệnh self.tail.next = node ghi đè liên kết từ ZM001 đến ZM002 bằng liên kết đến ZM003. Vì vậy, ZM002 không còn đi tới được từ head.
## 3. Dòng lệnh cần thêm trong add_last, và thêm ở nhánh nào
Thêm dòng:
self.tail = node
Đặt trong nhánh else, ngay sau:
self.tail.next = node
## 4. head và tail của morning sau add_first("ZM010")
Sau lệnh:
morning.add_first("ZM010")
Kết quả:
- head trỏ đến node ZM010.
- tail vẫn là None do hàm add_first() chưa cập nhật tail.
## 5. Vì sao self.tail.next = node báo AttributeError?
Vì self.tail đang bằng None. Chương trình không thể truy cập thuộc tính next của None, nên phát sinh lỗi AttributeError.
## 6. add_first cần làm thêm gì khi danh sách đang rỗng?
Cần kiểm tra danh sách rỗng và cập nhật tail bằng node mới:
if self.head is None:    self.tail = node
Đồng thời phải cập nhật head và tăng size.
## 7. Vì sao số bài là 3? Phương thức nào quên tăng size?
Vì add_last() tăng size ba lần, tương ứng với ba bài ZM001, ZM002, ZM003. Nhưng add_first() không tăng size, nên khi thêm ZM000, số bài vẫn là 3 thay vì 4.
Phương thức quên tăng size là add_first().
## 8. Sau khi sửa, hai thao tác còn là O(1) không? Vì sao?
Có. Cả add_first() và add_last() đều có độ phức tạp O(1) vì chỉ cần tạo node và cập nhật một số con trỏ (head, tail, next) cùng biến size, không cần duyệt toàn bộ danh sách.