# Phân tích và thiết kế: hàng chờ Viettel Post

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem hàng chờ | khco | Hiển thị danh sách khách đang chờ | Hàng chờ rỗng |
| Lấy số |Tên khách (str) | Tạo mã khách và thêm vào cuối hàng chờ | Tên khách không hợp lệ |
| Gọi khách tiếp theo | khco | Hiển thị thông tin khách được gọi và xóa khỏi đầu hàng chờ | Hàng chờ rỗng |
| Tra vị trí | Mã khách (str) | Hiển thị vị trí và số người đứng trước | Mã không hợp lệ hoặc không tồn tại |
| Khách bỏ về | Mã khách (str) | Xóa khách khỏi hàng chờ | Mã không hợp lệ hoặc không tồn tại |
| Thoát | Lựa chọn (int) | Kết thúc chương trình | Lựa chọn không hợp lệ |
## 2. Luồng chương trình
BẮT ĐẦU
   |
Khởi tạo hàng chờ
   |
Hiển thị menu
   |
Nhập lựa chọn
   |
Kiểm tra lựa chọn
   |
   +-- 1: Xem hàng chờ
   +-- 2: Lấy số
   +-- 3: Gọi khách tiếp theo
   +-- 4: Tra vị trí
   +-- 5: Khách bỏ về
   +-- 6: Thoát
   +-- Khác: Báo lỗi
   |
Quay lại menu nếu chưa thoát
   |
KẾT THÚC
## 3. Sơ đồ head, tail sau từng thao tác

## 4. Trường hợp biên

| Phương thức | Trường hợp | Trước | Sau / kết quả |
|---|---|---|---|
| add_last() | Hàng chờ rỗng | head = None, tail = None | head và tail cùng trỏ đến node mới |
| add_last() | Hàng chờ có khách | VP001 → VP002 | Thêm VP003 vào cuối, tail = VP003 |
| remove_first() | Hàng chờ rỗng | head = None | Phát sinh IndexError |
| remove_first() | Chỉ có một khách | head = tail = VP001 | head = None, tail = None |
| remove_first() | Có nhiều khách | VP001 → VP002 → VP003 | Xóa VP001, head = VP002 |
| remove() | Xóa khách đầu | VP001 → VP002 | head = VP002 |
| remove() | Xóa khách giữa | VP001 → VP002 → VP003 | Xóa VP002, còn VP001 → VP003 |
| remove() | Xóa khách cuối | VP001 → VP002 → VP003 | Xóa VP003, tail = VP002 |
| remove() | Mã không tồn tại | VP001 → VP002 | Không thay đổi hàng chờ, trả về False |
| find() | Mã không tồn tại | VP001 → VP002 | Trả về None |
| find() | Hàng chờ rỗng | head = None | Trả về None |
## 5. Big-O

| Phương thức | Big-O | Lý do |
|---|---|---|
| add_last() | O(1) | Có con trỏ tail, thêm trực tiếp vào cuối danh sách |
| remove_first() | O(1) | Chỉ cập nhật con trỏ head sang node tiếp theo |
| find() | O(1) | Phải duyệt danh sách để tìm mã khách |
| remove() | O(1) | Phải duyệt danh sách để tìm node cần xóa |
| to_text() | O(n) | Phải duyệt qua toàn bộ danh sách để tạo chuỗi |
| is_empty() | O(1) | Chỉ kiểm tra head có bằng None hay không |