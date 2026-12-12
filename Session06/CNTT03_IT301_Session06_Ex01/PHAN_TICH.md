# Phân tích và thiết kế: quầy thuốc Long Châu

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem quầy thuốc | LC101 | Panadol Extra | |
| Nhập thuốc | Mã (str), tên (str), số hộp (int) | | |
| Tra cứu thuốc | Mã thuốc (str) | Mã sai dạng; tên trống; số hộp không hợp lệ | Vị trí, tên, số hộp và số lần so sánh mã | Không có thuốc này |
| Bán thuốc | Mã thuốc (str), số hộp bán (int) | Cập nhật số hộp còn lại | Không có thuốc; số hộp không hợp lệ; bán quá số lượng |
| Thoát | Chọn 5 (int) | Thoát chương trình | Không có |
| Menu sai | Chọn ngoài 1–5 hoặc không phải số | Không có | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |
## 2. Luồng chương trình
1. Khởi tạo quầy thuốc bằng make_shelf().
2. Hiển thị menu gồm 5 chức năng.
3. Nhận lựa chọn của người dùng.
4. Xử lý theo lựa chọn:
   - Chọn 1: Hiển thị danh sách thuốc, size, capacity, copies.
   - Chọn 2: Nhập mã, tên, số hộp; kiểm tra dữ liệu. Nếu mã đã tồn tại thì cộng số hộp, nếu chưa có thì thêm thuốc mới.
   - Chọn 3: Nhập mã, tìm thuốc và hiển thị vị trí, số hộp, số lần so sánh.
   - Chọn 4: Nhập mã và số hộp cần bán; kiểm tra số lượng rồi cập nhật.
   - Chọn 5: Kết thúc chương trình.
5. Nếu nhập sai dữ liệu, hiển thị thông báo lỗi và quay lại menu.
6. Lặp lại cho đến khi người dùng chọn 5.
## 3. Mảng động khi thêm 1 đến 9 thuốc

| Lần thêm | size | capacity | copies |
|---|---|---|---|
1	1	1	0
2	2	2	1
3	3	4	3
4	4	4	3
5	5	8	7
6	6	8	7
7	7	8	7
8	8	8	7
9	9	16	15

Tổng số lần chép khi thêm n thuốc:

## 4. Tìm theo mã và Big-O

| Thao tác | Big-O | Lý do |
|---|---|---|
| append không đổi vùng | O(1) | Gán thuốc vào ô trống cuối cùng |
| append khi đổi vùng | O(n) | Tạo mảng mới và chép các phần tử cũ |
| find | O(1) | Tìm tuần tự từng mã thuốc |
| items | O(n) | Duyệt các phần tử đang sử dụng và bỏ qua ô trống |
| size | O(n) | Trả về biến đếm số thuốc |
| get | O(n) | Truy cập trực tiếp theo chỉ số |

Số lần so sánh của find trong trường hợp xấu nhất:
- Mã ở đầu: 1 lần so sánh.
- Mã ở cuối: n lần so sánh.
- Mã không tồn tại: n lần so sánh.