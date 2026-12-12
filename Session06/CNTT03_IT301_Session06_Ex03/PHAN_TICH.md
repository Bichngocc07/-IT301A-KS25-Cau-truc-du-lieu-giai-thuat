# Phân tích và thiết kế: dọn đơn Pharmacity

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem danh sách | Không có | In danh sách đơn hàng | Danh sách rỗng thì thông báo danh sách trống |
| 2. Nhận đơn | Mã đơn (str), số tiền (int) | Thêm đơn mới vào danh sách | Mã sai: Mã đơn không hợp lệ; tiền không phải số nguyên dương: Số tiền phải là số nguyên dương |
| 3. Hủy đơn | Mã đơn (str) | Chuyển các đơn cùng mã có trạng thái MOI thành HUY | Không tìm thấy: Không tìm thấy đơn; đơn đã hủy: Đơn đã bị hủy |
| 4.1. Bỏ đơn hủy | Không có | Đã bỏ <k> đơn hủy. Còn <n> đơn. | Danh sách rỗng vẫn xử lý bình thường |
| 4.2. Gộp đơn trùng | Không có | Đã gộp <k> đơn trùng. Còn <n> đơn. | Chỉ gộp các đơn trùng liền nhau; A, B, A không gộp |
| 4.3. Đảo thứ tự | Không có | Đã đảo thứ tự danh sách. | Danh sách rỗng hoặc một đơn vẫn xử lý bình thường | 
| 5. Thoát | Không có | Chúc quý khách một ngày tốt lành! | Không có |
## 2. Luồng chương trình
1. Khởi tạo danh sách 9 đơn mẫu bằng make_orders().
2. Hiển thị menu chính.
3. Nhận lựa chọn từ người dùng:
   - Chọn 1: Hiển thị danh sách đơn hàng.
   - Chọn 2: Nhập mã đơn và số tiền, kiểm tra dữ liệu rồi thêm đơn.
   - Chọn 3: Nhập mã đơn, tìm và chuyển trạng thái đơn từ MOI sang HUY.
   - Chọn 4: Hiển thị menu dọn danh sách:
     - Chọn 1: Gọi drop_cancelled() để bỏ đơn hủy.
     - Chọn 2: Gọi merge_duplicates() để gộp đơn trùng liền nhau.
     - Chọn 3: Gọi reverse_in_place() để đảo danh sách.
   - Chọn 5: Thoát chương trình.
4. Nếu nhập sai dữ liệu hoặc lựa chọn, hiển thị thông báo lỗi và quay lại menu.
5. Lặp lại cho đến khi người dùng chọn thoát.
## 3. Chạy tay compact

| Chỉ số đọc | Chỉ số ghi | Danh sách mã sau bước | Số lần gán |
|---|---|---|---|
| 0 | 0 | PC1001, PC1002, PC1003, PC1003, PC1004, PC1005, PC1005, PC1006, PC1007 | 0 |
| 1 | 1 | PC1001, PC1002, PC1003, PC1003, PC1004, PC1005, PC1005, PC1006, PC1007 | 0 |
| 2 | 1 | PC1001, PC1003, PC1003, PC1004, PC1005, PC1005, PC1006, PC1007 | 1 |

## 4. remove trong vòng lặp và dồn tại chỗ

| Cách | Số phần tử bị dịch | Big-O |
|---|---|---|
| remove trong vòng lặp | Mỗi lần xóa phải dịch các phần tử phía sau; nếu xóa nhiều đơn có thể phải dịch hàng tỷ phần tử | O(n²) trong trường hợp xấu |
| Dồn tại chỗ | Mỗi đơn chỉ được đọc một lần và ghi tối đa một lần; cuối cùng cắt phần dư một lần | O(n) |
