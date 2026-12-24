# Phân tích và thiết kế: bán hàng Phúc Long

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem thực đơn | Không cần nhập | Hiển thị mã món, tên món, giá tiền | Không có |
| | | | |
| 2. Bán món | Mã món (str), số ly (int) | Thông báo bán thành công và tổng số ly món đó trong ca | Mã không tồn tại: Lỗi: Không có món <MÃ>; số ly không hợp lệ: Lỗi: Số ly phải từ 1 đến 20 |
|  3. Thống kê ca | Không cần nhập | Hiển thị số ly từng món đã bán theo thứ tự thực đơn và tổng doanh thu | Ca chưa bán món nào: chỉ hiển thị Tổng doanh thu: 0đ |
| 4. Món bán chạy nhất | Không cần nhập | Hiển thị món có số ly bán cao nhất | Ca chưa bán món nào: Lỗi: Ca này chưa bán món nào |
| 5. Thoát | Chọn số 5 | Hiển thị thông báo thoát chương trình |Chọn ngoài 1–5: thông báo lựa chọn không hợp lệ |
## 2. Luồng chương trình
1. Tạo thực đơn bằng hàm make_menu().
2. Khởi tạo dict sales = {} để lưu tổng số ly từng món trong ca.
3. Hiển thị menu chính và nhận lựa chọn từ người dùng.
4. Xử lý theo lựa chọn:
   - Chọn 1: Hiển thị thực đơn.
   - Chọn 2: Nhập mã món và số ly. Chuẩn hóa mã bằng strip().upper(), kiểm tra mã món và số ly từ 1 đến 20. Nếu hợp lệ, cộng số ly vào dict sales.
   - Chọn 3: Duyệt thực đơn theo thứ tự, lấy số ly đã bán từ sales, tính doanh thu từng món và tổng doanh thu.
   - Chọn 4: Tìm số ly lớn nhất trong sales, liệt kê tất cả món có số ly bằng mức lớn nhất theo thứ tự thực đơn.
   - Chọn 5: Kết thúc chương trình.
5. Nếu nhập sai, thông báo lỗi và quay lại menu chính, không làm dừng chương trình.
6. Lặp lại cho đến khi người dùng chọn chức năng 5.
## 3. Dict sales sau từng lần bán

| Lần bán | sales sau lần bán |
|---|---|
| Ban đầu | {} |
| Bán td02, số ly 3 | {"TD02": 3} |
| Nhập XX99, số ly 1 | {"TD02": 3} (không thay đổi vì mã món không tồn tại) |

## 4. So sánh list các lần bán và dict đếm
