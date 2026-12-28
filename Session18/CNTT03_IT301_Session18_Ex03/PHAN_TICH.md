# Phân tích và thiết kế: lịch suất chiếu Galaxy

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| | | | |
| 1. Xem suất chiếu theo giờ | Lựa chọn 1 (int) | Danh sách suất chiếu theo giờ tăng dần, cùng giờ thì theo mã tăng dần; cuối danh sách in (xếp xong sau k lượt)v | Menu phụ sai: Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.
## 2. Luồng chương trình (cả menu phụ)
Bước 1: Khởi tạo chương trình
- Gọi make_shows() để tạo danh sách 5 suất chiếu mẫu.
- Lưu danh sách vào biến quản lý lịch chiếu.
- Hiển thị menu chính.
Bước 2: Nhận lựa chọn từ menu chính
- Nhập lựa chọn chức năng từ 1 đến 4.
- Nếu chọn 1: chuyển sang menu phụ xem suất chiếu.
- Nếu chọn 2: thực hiện chức năng thêm suất chiếu.
- Nếu chọn 3: thực hiện chức năng đặt vé.
- Nếu chọn 4: kết thúc chương trình.
- Nếu lựa chọn không hợp lệ: thông báo lỗi và hiển thị lại menu chính.
Bước 3: Xử lý chức năng xem suất chiếu
- Hiển thị menu phụ:
  - 1. Theo giờ chiếu
  - 2. Theo ghế trống
- Nhận lựa chọn từ người dùng.
- Nếu chọn 1:
  - Tạo bản sao danh sách suất chiếu.
  - Sắp xếp theo giờ tăng dần.
  - Nếu giờ giống nhau thì sắp xếp theo mã suất tăng dần.
- Nếu chọn 2:
  - Tạo bản sao danh sách suất chiếu.
  - Sắp xếp theo số ghế trống giảm dần.
  - Nếu số ghế giống nhau thì sắp xếp theo mã suất tăng dần.
- In danh sách sau khi sắp xếp.
- Suất có 0 ghế trống hiển thị Hết vé.
- In số lượt Bubble sort đã thực hiện.
- Không thay đổi danh sách gốc.
- Nếu menu phụ sai, in thông báo lỗi và quay lại menu chính.
Bước 4: Xử lý chức năng thêm suất chiếu
- Nhập mã suất, tên phim, giờ chiếu và số ghế trống.
- Chuẩn hóa mã suất thành chữ hoa.
- Kiểm tra mã suất không được để trống hoặc trùng.
- Kiểm tra tên phim không được để trống.
- Kiểm tra giờ chiếu đúng định dạng và nằm trong khoảng cho phép.
- Kiểm tra số ghế là số nguyên từ 0 đến 200.
- Nếu có dữ liệu sai, in thông báo lỗi tương ứng và không thêm suất.
- Nếu tất cả dữ liệu hợp lệ, thêm suất vào danh sách và thông báo thành công.
Bước 5: Xử lý chức năng đặt vé
- Nhập mã suất cần đặt vé.
- Nhập số vé cần đặt.
- Chuẩn hóa mã suất thành chữ hoa.
- Kiểm tra mã suất có tồn tại hay không.
- Kiểm tra số vé nằm trong khoảng từ 1 đến 10.
- Kiểm tra số ghế còn trống có đủ để đặt hay không.
- Nếu không đủ ghế, thông báo số ghế còn lại và không thay đổi dữ liệu.
- Nếu hợp lệ, trừ số ghế trống theo số vé đã đặt.
Bước 6: Kết thúc hoặc quay lại menu chính
- Sau khi hoàn thành chức năng 1, 2 hoặc 3, quay lại menu chính.
- Nếu chọn 4, thoát chương trình.
## 3. Hàm so sánh cho hai cách xếp
Hàm so sánh dùng để xác định suất chiếu A có đứng trước suất chiếu B hay không.

Cách 1: Xếp theo giờ chiếu tăng dần

So sánh giờ chiếu của hai suất.

Suất có giờ chiếu sớm hơn sẽ đứng trước.

Nếu hai suất có cùng giờ chiếu thì so sánh mã suất theo thứ tự chữ cái tăng dần.

Điều kiện:

if a[2] != b[2]:
    return a[2] < b[2]
return a[0].upper() < b[0].upper()

Ví dụ: S2 (09:15) đứng trước S4 (10:45). Nếu S1 và S5 cùng giờ thì mã S1 đứng trước S5.

Cách 2: Xếp theo số ghế trống giảm dần

So sánh số ghế trống của hai suất.

Suất có nhiều ghế trống hơn sẽ đứng trước.

Nếu hai suất có cùng số ghế trống thì so sánh mã suất theo thứ tự chữ cái tăng dần.

Điều kiện:

if a[3] != b[3]:
    return a[3] > b[3]
return a[0].upper() < b[0].upper()

Ví dụ: S2 có 120 ghế trống nên đứng trước S1 có 42 ghế trống. S1 và S5 cùng có 42 ghế trống nên S1 đứng trước S5.

Nhận xét: Hai cách xếp đều sử dụng Bubble sort. Chỉ khác nhau ở điều kiện so sánh. Khi hai suất đã đúng thứ tự thì không đổi chỗ.
## 4. Bubble sort có cờ: giải thuật, lưu đồ, chạy tay
Bubble sort thực hiện so sánh hai suất chiếu đứng cạnh nhau. Nếu hai suất chưa đúng thứ tự thì đổi chỗ cho nhau.

Các bước thực hiện:

Tạo một bản sao của danh sách suất chiếu để không làm thay đổi lịch gốc.

Khởi tạo biến đếm số lượt bằng 0.

Bắt đầu một lượt sắp xếp và đặt cờ swapped = False.

Duyệt các cặp suất chiếu đứng cạnh nhau.

Nếu suất phía sau phải đứng trước suất phía trước thì đổi chỗ hai suất và đặt swapped = True.

Kết thúc lượt, tăng biến đếm số lượt lên 1.

Nếu swapped == False, không có lần đổi chỗ nào xảy ra, chứng tỏ danh sách đã được sắp xếp và dừng chương trình.

Nếu swapped == True, tiếp tục lượt tiếp theo.