# Phân tích và thiết kế: tiết kiệm tích lũy Techcombank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Nhập tiền gửi và lãi suất | Tiền gửi (str), lãi suất (str) | Lưu tiền gốc và lãi suất | Lỗi: Số tiền phải là số nguyên từ 1.000.000 đến 10.000.000.000; Lỗi: Lãi suất phải từ 0 đến 20 (%/năm), tối đa 2 chữ số thập phân |
| 2. Tính số dư sau n tháng | Số tháng (int, từ 1–600) | In số dư sau n tháng | Lỗi: ... nếu số tháng không hợp lệ; chưa nhập dữ liệu thì in Chưa nhập tiền gửi và lãi suất (chức năng 1). |
| 3. Tính tháng đạt mục tiêu | Số tiền mục tiêu (int) | Cần <k> tháng để đạt <tiền>. | Số dư không tăng, không bao giờ đạt mục tiêu; Cần hơn 600 tháng để đạt mục tiêu |
| 4. Xem bảng số dư cuối năm | Số năm (int, từ 1–50) | In Năm <i>: <tiền> cho từng năm | Lỗi: ... nếu số năm không hợp lệ; chưa nhập dữ liệu thì in Chưa nhập tiền gửi và lãi suất (chức năng 1). |
| 5. Thoát | Lựa chọn menu (int) | In lời chào tạm biệt | Lựa chọn không hợp lệ thì in Lỗi: ... |

## 2. Luồng chương trình
 1.Hiển thị menu gồm 5 chức năng.
 2.Người dùng chọn chức năng.
3.Nếu chọn chức năng 1:
   -Nhập tiền gửi và lãi suất.
   -Kiểm tra dữ liệu hợp lệ.
   -Lưu tiền gốc và lãi suất.
 4.Nếu chọn chức năng 2, 3 hoặc 4:
   -Kiểm tra đã nhập tiền gửi và lãi suất chưa.
   -Nếu chưa nhập, thông báo yêu cầu thực hiện chức năng 1.
   -Nếu đã nhập, nhận dữ liệu cần thiết và gọi hàm tính toán tương ứng.
5. Nếu chọn chức năng 5, kết thúc chương trình.
6. Nếu nhập sai, in thông báo lỗi và quay lại menu.
## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| balance_after | months == 0, trả về số dư hiện tại | Tính lãi tháng, cộng vào gốc rồi gọi lại với months - 1 | Số tháng giảm dần về 0 |
| months_to_reach | Số dư hiện tại >= target, trả về số tháng |   lãi, cộng vào gốc rồi gọi lại với months + 1| Khi đạt mục tiêu thì trả kết quả; nếu không tăng hoặc quá 600 tháng thì báo lỗi |
| yearly_table | years == 0, trả về danh sách rỗng | Tính số dư sau 12 tháng, thêm vào danh sách rồi gọi lại với years - 1 | Số năm giảm dần về 0 |

## 4. Độ sâu đệ quy và giới hạn 600 tháng
- balance_after: Mỗi lần gọi xử lý 1 tháng. Với tối đa 600 tháng, độ sâu đệ quy tối đa khoảng 601 lần gọi.
- months_to_reach: Mỗi lần gọi tương ứng 1 tháng. Giới hạn 600 tháng để tránh đệ quy quá sâu.
- yearly_table: Mỗi lần gọi xử lý 1 năm. Tối đa 50 năm tương ứng 50 lần gọi hàm bảng năm, ngoài các lần gọi balance_after để tính 12 tháng mỗi năm.
- Nếu chưa đạt mục tiêu sau 600 tháng, chương trình báo Cần hơn 600 tháng để đạt mục tiêu.
- Nếu tiền lãi mỗi tháng bằng 0 và chưa đạt mục tiêu, chương trình báo Số dư không tăng, không bao giờ đạt mục tiêu để tránh gọi đệ quy vô hạn.
