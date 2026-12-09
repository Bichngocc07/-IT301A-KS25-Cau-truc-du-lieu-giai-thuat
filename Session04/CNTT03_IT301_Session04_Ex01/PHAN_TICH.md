# Phân tích và thiết kế: thẻ thành viên Highlands

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem lịch sử và điểm | | | |
| Thêm hóa đơn | | | | |
| # Phân tích và thiết kế: thẻ thành viên Highlands

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem lịch sử và điểm | Không cần nhập | Hiển thị danh sách hóa đơn, tổng điểm và hạng thẻ | Nếu rỗng: Chưa có hóa đơn nào. |
| Thêm hóa đơn | Số tiền | Đã thêm hóa đơn <tiền>. Điểm mới: <p>. | Sai: Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000|
| Đếm hóa đơn lớn | Nhập ngưỡng | Có <k> hóa đơn từ <ngưỡng> trở lên | Sai: Lỗi: Ngưỡng phải là số nguyên dương |
| Hóa đơn lớn nhất| Không cần nhập | Hóa đơn lớn nhất: <tiền> |
| Thoát | Lựa chọn 1–5 | Cảm ơn quý khách. Hẹn gặp lại! | Menu sai: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |
## 2. Luồng chương trình
 1.Khởi tạo danh sách hóa đơn.
 2.Hiển thị menu chức năng từ 1 đến 5.
 3.Nhận lựa chọn của người dùng.
 4.Xử lý theo lựa chọn:
   -Chọn 1: Hiển thị lịch sử, tính tổng điểm và hạng thẻ.
   -Chọn 2: Nhập số tiền, kiểm tra hợp lệ rồi thêm hóa đơn vào cuối danh sách.
   -Chọn 3: Nhập ngưỡng, kiểm tra hợp lệ rồi đếm hóa đơn đạt ngưỡng.
   -Chọn 4: Tìm hóa đơn lớn nhất.
   -Chọn 5: In lời chào và kết thúc chương trình.
 5.Nếu lựa chọn hoặc dữ liệu sai, in thông báo lỗi và quay lại menu.

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| total_points | | | |
| count_big | | | |
| largest | | | |

Chuỗi lời gọi của total_points([45000, 120000, 59000]):

## 4. Hội viên có 5.000 hóa đơn
|  | | | |
## 2. Luồng chương trình

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| total_points | | | |
| count_big | | | |
| largest | | | |

Chuỗi lời gọi của total_points([45000, 120000, 59000]):

## 4. Hội viên có 5.000 hóa đơn
