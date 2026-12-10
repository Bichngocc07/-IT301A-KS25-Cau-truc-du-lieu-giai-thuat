# Phân tích lỗi: bảng giá cước theo km

## 1. last() với bảng 4 mức
Bảng giá có 4 mức: [12000, 10000, 9000, 8000].

size() trả về 4, nhưng chỉ số cuối cùng là 3. Mã cũ gọi self.get(self.size()), tức get(4), nên bị lỗi.

Cách sửa: return self.get(self.size() - 1).
## 2. Điều kiện trong _check; vì sao lỗi là list index out of range

| Chỉ số | Đặc tả | _check của mã hiện tại |
|---|---|---|
| -1 | Không hợp lệ | Báo lỗi |
| 3 | Hợp lệ | Cho phép |
| 4 | Không hợp lệ | Cho phép sai, sau đó báo list index out of range |
Lỗi xảy ra vì _check cho phép chỉ số bằng size(). Khi truy cập self._data[4], danh sách chỉ có các chỉ số từ 0 đến 3 nên Python báo list index out of range.
## 3. _data và size() sau set(1, 11000)
Mã cũ dùng insert(1, 11000) nên chèn thêm một phần tử vào vị trí 1.
- _data mới: [12000, 11000, 10000, 9000, 8000].
- size() mới: 5.
- Có 3 phần tử cũ bị dịch sang phải.
Cách sửa: dùng self._data[i] = value để thay thế giá trị, không làm tăng số mức giá.
## 4. Big-O sau khi sửa

| Thao tác | Big-O |
|---|---|
| get | O(1) |
| set | O(1) |
| size | O(1) |
| last | O(1) |

## 5. Vì sao không đọc thẳng _data
Không nên đọc trực tiếp _data vì đây là dữ liệu nội bộ của lớp. Nên sử dụng các phương thức như get(), size() và last() để đảm bảo tính đóng gói, bảo vệ dữ liệu và dễ thay đổi cách cài đặt sau này.
## 6. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| FareTable([12000]).last() | Trả về 12000 | Đạt |
| get(4) với bảng 4 mức | Báo IndexError | Đạt |
| get(-1) | Báo IndexError | Đạt |
| set(3, 7000) với bảng [12000, 10000, 9000, 8000] | [12000, 10000, 9000, 7000], size = 4 | Đạt |