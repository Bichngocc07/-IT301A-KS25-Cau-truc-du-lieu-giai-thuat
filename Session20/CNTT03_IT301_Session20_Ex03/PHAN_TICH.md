# Phân tích và thiết kế: lịch suất chiếu CGV

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lịch theo tiêu chí | Tiêu chí (int): 1, 2 hoặc 3 | Danh sách suất chiếu đã sắp xếp theo tiêu chí được chọn | Lỗi: Tiêu chí phải là 1, 2 hoặc 3 |
| 2. Đặt vé | Mã suất (str), số vé (int) | Đã đặt vé suất <mã>, còn <n> ghế | Lỗi: Không có suất <mã>; Lỗi: Suất <mã> đã hết vé; Lỗi: Số vé phải từ 1 đến <ghế trống> |
| 3. Xem suất còn vé | Không cần nhập | Danh sách suất có ghế trống lớn hơn 0, sắp xếp theo giờ tăng và phòng tăng | Suất hết vé không xuất hiện trong danh sách |
| 4. Thoát | Lựa chọn (int): 4 | Kết thúc chương trình và in Tạm biệt! | Lựa chọn ngoài 1–4 được báo lỗi theo yêu cầu của chương trình |
## 2. Luồng chương trình
Hiển thị menu chính gồm 4 chức năng.
Nhận lựa chọn của người dùng:
Nếu chọn 1: hiển thị menu phụ, nhận tiêu chí 1, 2 hoặc 3, sau đó gọi hàm sắp xếp và in danh sách.
Nếu chọn 2: nhập mã suất và số vé, kiểm tra dữ liệu rồi thực hiện đặt vé.
Nếu chọn 3: lọc các suất còn ghế trống, sau đó sắp xếp theo tiêu chí 1 và in danh sách.
Nếu chọn 4: kết thúc chương trình.
Nếu xảy ra lỗi dữ liệu, in thông báo bắt đầu bằng Lỗi: và tiếp tục quay lại menu chính.
Khi xem lịch, sử dụng sorted() để tạo danh sách mới, không thay đổi danh sách gốc.
Khi đặt vé thành công, cập nhật số ghế trống của suất tương ứng.
## 3. Khóa tuple của ba tiêu chí, chạy tay tiêu chí 2

## 4. Vì sao reverse=True sai
Nếu sử dụng khóa (ghế trống, giờ, phòng) kết hợp reverse=True, Python sẽ đảo chiều so sánh của toàn bộ tuple.

Ba suất có cùng 42 ghế:
| Mã suất | Khóa |
| S03 | (42, "09:15", "P2") |
| S06 | (42, "19:30", "P1") |
| S01 | (42, "19:30", "P3") |
Khi sử dụng reverse=True, giờ muộn hơn sẽ được xếp trước giờ sớm hơn. Nếu cùng giờ, phòng lớn hơn cũng được xếp trước phòng nhỏ hơn.

Thứ tự sai của nhóm 42 ghế là:

S01, S06, S03.

Trong khi thứ tự đúng phải là:

S03, S06, S01.

Vì vậy, cần sử dụng khóa (-s[4], s[2], s[3]) và không dùng reverse=True. Cách này chỉ đảo chiều tiêu chí số ghế trống, còn giờ và phòng vẫn tăng dần.
## 5. Big-O, sorted và list.sort()
