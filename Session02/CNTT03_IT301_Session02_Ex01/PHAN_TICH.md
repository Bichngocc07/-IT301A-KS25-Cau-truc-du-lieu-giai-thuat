# Phân tích và thiết kế: đơn giao trong ngày GHTK

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 Xem danh sách | Danh sách đơn (list) |Hiển thị danh sách đơn, số đơn và tổng tiền thu hộ | Danh sách đơn đang trống |
| 2 | Thêm đơn | Thông báo thêm đơn thành công và số lượng đơn hiện tại | Mã đơn không được để trống; mã đơn đã tồn tại; người nhận không được để trống; quận không được để trống; tiền thu hộ phải là số nguyên không âm |
| 3 Tra cứu| Mã đơn | Hiển thị thông tin đơn hàng và số lần so sánh mã | |
| 4 | | | |
| Menu | Lựa chọn | Gọi chức năng tương ứng với lựa chọn từ 1 đến 5 | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5 |

## 2. Luồng chương trình
Chọn 1: Hiển thị danh sách đơn và tổng tiền thu hộ.

Chọn 2: Nhập thông tin đơn hàng mới, kiểm tra dữ liệu và thêm vào cuối danh sách nếu hợp lệ.

Chọn 3: Nhập mã đơn và thực hiện tìm kiếm tuần tự.

Chọn 4: Nhập tên quận và đếm số đơn thuộc quận đó.

Chọn 5: Lưu ca làm việc, hiển thị thông báo tạm biệt và kết thúc chương trình.
## 3. Số lần so sánh của tra cứu

| Trường hợp | 5 đơn mẫu | n đơn |
|---|---|---|
| Mã ở đầu | 1 | 1 |
| Mã ở cuối | 5 | n |
| Mã không có | 5 | n |

## 4. Big-O

| Chức năng | Big-O thời gian | Lý do |
|---|---|---|
| Xem danh sách | O(n) | Duyệt qua toàn bộ danh sách để hiển thị các đơn |
