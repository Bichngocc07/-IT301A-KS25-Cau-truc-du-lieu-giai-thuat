# Phân tích và thiết kế: đơn giao trong ngày GHTK

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 Xem danh sách | Danh sách đơn | Hiển thị danh sách đơn, số đơn và tổng tiền thu hộ | Danh sách đơn đang trống |
| 2 Thêm đơn hàng | Thông báo thêm đơn thành công và số lượng đơn hiện tại | | |
| 3 Tra cứu đơn hàng | Tìm thấy đơn | Không tìm thấy đơn | |
| 4 Đếm đơn theo quận | Đếm theo đơn quận | Tên quận không tồn tại | | |
| Menu | | Chạy các chức năng 1-4 và thoát | Lựa chọn không hợp lệ|

## 2. Luồng chương trình
Chọn 1: Hiển thị danh sách đơn và tổng tiền thu hộ.
Chọn 2: Nhập thông tin đơn hàng mới, kiểm tra dữ liệu và thêm vào cuối danh sách nếu hợp lệ.
    - Mã đơn hàng
    - Tên người dùng 
Chọn 3: Nhập mã đơn và thực hiện tìm kiếm tuần tự.

Chọn 4: Nhập tên quận và đếm số đơn thuộc quận đó.

Chọn 5: Lưu ca làm việc, hiển thị thông báo tạm biệt và kết thúc chương trình.
## 3. Số lần so sánh của tra cứu

| Trường hợp | 5 đơn mẫu | n đơn |
|---|---|---|
| Mã ở đầu | | |
| Mã ở cuối | | |
| Mã không có | | |

## 4. Big-O

| Chức năng | Big-O thời gian | Lý do |
|---|---|---|
| | | |