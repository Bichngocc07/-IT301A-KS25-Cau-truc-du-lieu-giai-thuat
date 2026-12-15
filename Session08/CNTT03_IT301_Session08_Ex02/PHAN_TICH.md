# Phân tích và thiết kế: Xem tiếp FPT Play

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem danh sách | Không cần nhập | Hiển thị danh sách chương trình và số lượng chương trình | Danh sách rỗng: hiển thị None, số chương trình bằng 0 |
| Mở một chương trình | Tên chương trình (str) | Đưa chương trình lên đầu danh sách, in Đang xem: <tên>. | Tên trống hoặc dài hơn 40 ký tự: thông báo lỗi |
| Mở chương trình đã có | Tên chương trình (str) | Xóa vị trí cũ và chuyển chương trình lên đầu, không tạo bản trùng | Nếu chương trình đang ở đầu thì giữ nguyên vị trí |
| Mở chương trình thứ sáu | Tên chương trình (str) | Thêm chương trình mới vào đầu danh sách | Vượt quá 5 chương trình: in Đã bỏ chương trình cũ nhất: <tên>. |
| Xem tiếp | Không cần nhập | Hiển thị chương trình ở đầu danh sách | Danh sách rỗng: thông báo chưa có chương trình để xem |
| Đánh dấu đã xem xong | Tên chương trình (str) | Xóa chương trình khỏi danh sách | Tên không tồn tại: thông báo không tìm thấy chương trình |
| Thoát | Lựa chọn (int) | Kết thúc chương trình | Lựa chọn ngoài khoảng 1–5: thông báo lựa chọn không hợp lệ |
## 2. Luồng chương trình
BẮT ĐẦU
   |
   v
Khởi tạo danh sách mẫu
   |
   v
Hiển thị menu
   |
   v
Nhập lựa chọn
   |
   v
Kiểm tra lựa chọn
   |
   +---- 1: Xem danh sách và số chương trình
   |
   +---- 2: Nhập tên chương trình
   |         |
   |         v
   |     Kiểm tra tên hợp lệ
   |         |
   |         v
   |     Xóa chương trình trùng nếu có
   |         |
   |         v
   |     Thêm chương trình vào đầu
   |         |
   |         v
   |     Nếu vượt quá 5 thì xóa tail
   |
   +---- 3: Xem chương trình đầu danh sách
   |
   +---- 4: Nhập tên và xóa chương trình đã xem
   |
   +---- 5: Thoát chương trình
   |
   +---- Khác: Thông báo lỗi
   |
   v
Quay lại menu nếu chưa thoát
   |
   v
KẾT THÚC
## 3. Sơ đồ head, tail

## 4. Trường hợp biên

| Phương thức | Trường hợp | Trước | Sau / kết quả |
|---|---|---|---|
| | | | |

## 5. Big-O
| add_first() | 	| O(1) |	 | Chỉ tạo node và cập nhật con trỏ head |
| remove() |	| O(n) |	| Phải duyệt danh sách để tìm chương trình cần xóa |
| watch() |	O(n) |	| Phải tìm chương trình trùng trước khi đưa lên đầu |
| remove_first() |	| O(1) |	Chỉ cập nhật head sang node tiếp theo |
| remove_last() |	| O(n) | 	Phải duyệt đến node đứng trước tail |
| count()	| O(n) |	| Duyệt toàn bộ danh sách để đếm chương trình |
| to_text()	| O(n)| 	| Duyệt toàn bộ danh sách để tạo chuỗi hiển thị |