# Phân tích và thiết kế: thứ tự lên máy bay Vietjet

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem thứ tự lên máy bay | Không nhập | In danh sách khách theo thứ tự ưu tiên, gồm mã vé, nhóm và ghế. | Danh sách rỗng: Không còn khách chờ. Không thay đổi danh sách check-in ban đầu. |
| 2. Check-in hành khách | Mã vé (str), nhóm (str), ghế (str) | Thêm khách vào danh sách, in Đã check-in VJ1007. | Mã vé sai: Mã vé phải có dạng VJ và 4 chữ số; mã trùng: Hành khách đã check-in: <mã>; nhóm sai: Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường; ghế sai: Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F; ghế trùng: Ghế <ghế> đã có người. |
| 3. Mời khách lên máy bay | Số khách cần mời (str hoặc int) | Sắp xếp danh sách, mời k khách đầu tiên, xóa khách đã mời khỏi danh sách chờ. In Mời lên máy bay: <mã>, <mã>. | k không phải số nguyên, k = 0 hoặc k lớn hơn số khách chờ: Số khách phải từ 1 đến <n>. |
| 4. Thoát | Không nhập | In Tạm biệt! và kết thúc chương trình. | Không có. |
| Nhập menu sai | Lựa chọn (str) | Không có. | In Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4. |
## 2. Luồng chương trình
Bước 1. Khởi tạo

Gọi hàm make_passengers() để tạo danh sách 6 khách mẫu.

Mỗi khách có cấu trúc [mã vé, nhóm, ghế].

Hiển thị menu chính.

Bước 2. Xử lý lựa chọn

Chọn 1 – Xem thứ tự lên máy bay:

Sao chép danh sách khách hiện tại.

Sử dụng Insertion sort để sắp xếp bản sao.

In danh sách theo thứ tự ưu tiên.

Nếu danh sách rỗng, in Không còn khách chờ.

Không làm thay đổi danh sách gốc.

Chọn 2 – Check-in hành khách:

Nhập mã vé, nhóm và ghế.

Chuẩn hóa mã vé thành chữ hoa.

Chuẩn hóa nhóm về tên nhóm hợp lệ.

Chuẩn hóa ghế thành chữ hoa.

Kiểm tra định dạng mã vé.

Kiểm tra mã vé đã tồn tại.

Kiểm tra nhóm hợp lệ.

Kiểm tra định dạng ghế.

Kiểm tra ghế đã có người hay chưa.

Nếu tất cả hợp lệ, thêm khách vào danh sách và in thông báo thành công.

Chọn 3 – Mời khách lên máy bay:

Nhập số khách cần mời k.

Kiểm tra k là số nguyên và nằm trong khoảng từ 1 đến số khách đang chờ.

Sắp xếp danh sách theo thứ tự ưu tiên bằng Insertion sort.

Lấy k khách đầu tiên.

Xóa những khách đã được mời khỏi danh sách chờ.

In danh sách mã vé được mời.

Chọn 4 – Thoát:

In Tạm biệt!.

Kết thúc chương trình.

Nhập lựa chọn khác:

In thông báo lỗi.

Quay lại menu chính.

Bước 3. Lặp lại

Sau khi hoàn thành một chức năng, chương trình quay lại menu chính.

Nếu dữ liệu không hợp lệ, chỉ thông báo lỗi, không làm dừng chương trình.

Chương trình chỉ kết thúc khi người dùng chọn chức năng 4.
## 3. Khóa so sánh ba tiêu chí
Thứ tự ưu tiên lên máy bay gồm ba tiêu chí:
Nhóm khách: Hỗ trợ đặc biệt trước, SkyBoss thứ hai, Thường cuối cùng.
Hàng ghế: Trong cùng nhóm, hàng ghế có số lớn hơn được lên trước.
Chữ ghế: Nếu cùng nhóm và cùng hàng, chữ ghế theo thứ tự A đến F.
| Nhóm | Giá trị ưu tiên | 
| Hỗ trợ đặc biệt | 0 |
| SkyBoss | SkyBoss |
## 4. Insertion sort: giải thuật, lưu đồ, chạy tay
4.1. Giải thuật

Insertion sort là thuật toán sắp xếp chèn. Thuật toán chia danh sách thành hai phần: phần đã được sắp xếp và phần chưa được sắp xếp.

Ở mỗi lượt:

Lấy một khách ở phần chưa sắp xếp làm khách cần chèn (key).

So sánh khách đó với các khách đứng trước.

Dịch chuyển những khách có khóa lớn hơn sang phải.

Chèn khách cần xét vào đúng vị trí.

Lặp lại đến khi tất cả khách được sắp xếp.