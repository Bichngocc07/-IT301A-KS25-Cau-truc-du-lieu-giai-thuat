# PHÂN TÍCH VÀ THIẾT KẾ: KHO SÁCH FAHASA

## 1. Input / Output

| Chức năng | Input | Output | Trường hợp lỗi |
|---|---|---|---|
| Xem kho | Danh sách sách | Danh sách, tổng số cuốn, trị giá kho | Kho trống |
| Nhập sách | Mã, tên, giá, số lượng | Thêm sách hoặc cộng dồn tồn kho | Mã trống, tên trống, giá/số lượng không hợp lệ |
| Bán sách | Mã sách, số lượng bán | Số lượng tồn còn lại | Mã không tồn tại, không đủ sách |
| Top 3 | Danh sách sách | 3 sách tồn nhiều nhất | Kho trống |
| Menu | Lựa chọn 1–5 | Thực hiện chức năng | Lựa chọn không hợp lệ |

## 2. Luồng chương trình

1. Khởi tạo kho bằng `make_books()`.
2. Hiển thị menu và nhận lựa chọn.
3. Lựa chọn 1: xem kho và tính tổng.
4. Lựa chọn 2: nhập sách, mã cũ thì cộng dồn, mã mới thì thêm.
5. Lựa chọn 3: tìm sách và trừ số lượng tồn.
6. Lựa chọn 4: hiển thị Top 3.
7. Lựa chọn 5: thoát chương trình.
8. Dữ liệu sai thì thông báo lỗi và quay lại menu.

## 3. Top 3 và bộ nhớ phụ

Không sắp xếp trực tiếp danh sách kho vì sẽ làm thay đổi thứ tự ban đầu. Cần tạo bản sao rồi sắp xếp giảm dần theo số lượng tồn. Python sort ổn định nên các sách bằng số lượng vẫn giữ thứ tự ban đầu.

Bộ nhớ phụ: O(n).

## 4. Big-O

| Chức năng | Thời gian |
|---|---|
| Xem kho | O(n) |
| Nhập sách | O(n) |
| Bán sách | O(n) |
| Top 3 | O(n log n) |
