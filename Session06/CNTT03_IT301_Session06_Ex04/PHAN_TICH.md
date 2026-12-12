# Phân tích và thiết kế: lộ trình Ahamove

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lộ trình | kco | In các điểm dừng theo thứ tự, cách nhau bằng -> | Lộ trình rỗng: Lộ trình chưa có điểm dừng. |
| 2. Chèn điểm dừng | Vị trí (int), tên điểm (str) | Đã chèn vào vị trí <i> (dịch <k> điểm). | Vị trí sai: Vị trí phải từ 1 đến n + 1; tên trống: Tên điểm dừng không được để trống |
| 3. Xóa điểm dừng | Vị trí (int) | Đã xóa <tên> (dịch <k> điểm). | Vị trí sai hoặc danh sách rỗng: Vị trí phải từ 1 đến n |
| 4.1. Đảo lộ trình | kco | Đã đảo ngược lộ trình (<k> lần đổi chỗ). | Danh sách rỗng hoặc một điểm: không lỗi |
| 4.2. Xoay lộ trình | Vị trí bắt đầu k (int) | Đã xoay lộ trình từ điểm <k> (<số lần đổi chỗ> lần đổi chỗ). | k ngoài khoảng: Vị trí phải từ 1 đến n |
| 5. Thoát | kco | Chúc tài xế thượng lộ bình an! | kco |

## 2. Luồng chương trình
1. Khởi tạo lộ trình bằng make_route().
2. Hiển thị menu chính.
3. Nhập lựa chọn từ 1 đến 5:
   - Chọn 1: Hiển thị các điểm dừng theo thứ tự.
   - Chọn 2: Nhập vị trí và tên điểm dừng, kiểm tra dữ liệu rồi chèn vào lộ trình.
   - Chọn 3: Nhập vị trí cần xóa, xóa điểm và hiển thị số điểm đã dịch.
   - Chọn 4: Hiển thị menu phụ:
     - Chọn 1: Đảo ngược toàn bộ lộ trình.
     - Chọn 2: Nhập vị trí k và xoay lộ trình để điểm thứ k trở thành điểm đầu tiên.
   - Chọn 5: Thoát chương trình.
4. Nếu nhập sai dữ liệu, in thông báo lỗi và quay lại menu.
5. Tiếp tục cho đến khi người dùng chọn thoát.
## 3. Số điểm phải dịch

| Thao tác | Vị trí 1 | Giữa | Cuối | Big-O |
|---|---|---|---|---|
| Chèn | n điểm | Khoảng n/2 điểm | 0 điểm | O(n) |
| Xóa | 0 diem | Khoảng n/2 điểm | 0 điểm | O(n) |

## 4. Xoay bằng ba lần đảo

| Bước | Lộ trình sau bước |
|---|---|
| Đảo đoạn đầu | A → B → C → D → E |
| Đảo đoạn sau | B → A → C → D → E |
| Đảo cả list | C → D → E → A → B |

Số lần đổi chỗ, bộ nhớ phụ:
- Cách ba lần đảo: O(1), chỉ dùng hai chỉ số và biến tạm.
- Cách cắt lát tạo list mới: O(n), cần thêm bộ nhớ để lưu danh sách mới.
