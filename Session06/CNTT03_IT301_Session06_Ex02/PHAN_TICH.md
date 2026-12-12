# Phân tích và thiết kế: sơ đồ ghế CGV

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem sơ đồ | Không cần nhập | Hiển thị sơ đồ ghế và số ghế trống | Không có |
| 2. Đặt ghế |Tên ghế (str), ví dụ C5 | Đã đặt ghế C5.| Ghế không hợp lệ; Ghế ngoài phòng chiếu; Ghế C5 đã có người đặt |
| 3. Hủy ghế | Tên ghế (str), ví dụ C5 | Đã hủy ghế C5. | Ghế không hợp lệ; Ghế ngoài phòng chiếu; Ghế C5 chưa được đặt |
| 4. Tìm ghế liền nhau | Số người (int), từ 1–10 | Gợi ý: A5 đến A7 | Số người phải là số nguyên từ 1 đến 10; Không còn đủ ghế liền nhau |
| 5. Thoát | Lựa chọn menu (str) | Cảm ơn quý khách! | Không có 
## 2. Luồng chương trình
1. Khởi tạo phòng chiếu gồm 5 hàng, mỗi hàng có 10 ghế.
2. Đặt trước các ghế A3, A4, C5, C6, C7, E1.
3. Hiển thị menu gồm 5 chức năng.
4. Nhận lựa chọn của nhân viên:
   - Chọn 1: Hiển thị sơ đồ và số ghế trống.
   - Chọn 2: Nhập tên ghế, kiểm tra hợp lệ rồi đặt ghế.
   - Chọn 3: Nhập tên ghế, kiểm tra hợp lệ rồi hủy ghế.
   - Chọn 4: Nhập số người, tìm khối ghế trống liền nhau đầu tiên.
   - Chọn 5: Kết thúc chương trình.
5. Nếu dữ liệu sai, hiển thị thông báo lỗi và quay lại menu.
6. Lặp lại cho đến khi chọn thoát.
## 3. Sơ đồ tham chiếu; kiểm chứng bằng is

## 4. Công thức chỉ số và Big-O

| Thao tác | Big-O theo R, C | Lý do |
|---|---|---|
| Đặt ghế | O(1) | Truy cập trực tiếp bằng chỉ số hàng và cột. |
| Hủy ghế | O(1) | Truy cập trực tiếp và đổi trạng thái ghế. |
| Đếm ghế trống | O(R × C) | Duyệt toàn bộ các hàng và ghế. |
| Tìm khối ghế liền nhau | O(R × C) | Duyệt từng hàng, kiểm tra các ghế liên tiếp.|
| Khởi tạo phòng | O(R × C) | Tạo R hàng, mỗi hàng có C ghế. |
Trong đó:
- R: Số hàng ghế.
- C: Số ghế trong mỗi hàng.