# Phân tích lỗi: ô "Chuyến rẻ nhất"

## 1. Cây chia và các lần trộn của mã hiện tại

## 2. Lần trộn đưa FT103 lên trước
FT101 và FT103 đều có giá vé 250.

Trong mã hiện tại, điều kiện so sánh là:

if key(left[i]) < key(right[j]):

Khi hai giá vé bằng nhau, điều kiện < trả về False. Chương trình chạy nhánh else và lấy FT103 ở nửa bên phải trước FT101 ở nửa bên trái.

Vì vậy, FT103 bị đưa lên trước FT101 mặc dù FT101 khởi hành sớm hơn.
## 3. Tính ổn định và dấu so sánh
Merge Sort ổn định là thuật toán giữ nguyên thứ tự ban đầu của các phần tử khi chúng có cùng giá trị khóa sắp xếp.

Để sửa lỗi, thay dấu < bằng <=:

if key(left[i]) <= key(right[j]):

Khi hai giá vé bằng nhau, chương trình lấy phần tử bên trái trước. Nhờ đó, FT101 vẫn đứng trước FT103.
## 4. Vì sao lỗi không lộ khi giá khác nhau
Khi hai chuyến có giá vé khác nhau, phép so sánh < vẫn xác định được chuyến nào có giá thấp hơn nên kết quả sắp xếp theo giá vẫn đúng.

Lỗi chỉ xuất hiện khi hai chuyến có cùng giá vé. Khi đó, mã hiện tại ưu tiên phần tử bên phải thay vì giữ thứ tự ban đầu.
## 5. Lát cắt với k âm và cách sửa


5. Lát cắt với k âm và cách sửa

Trong Python, ranked[:k] với k = -1 sẽ lấy tất cả phần tử trừ phần tử cuối cùng.

Ví dụ:

ranked = ["FT101", "FT103", "FT110"]
print(ranked[:-1])

Kết quả:

["FT101", "FT103"]

Điều này không đúng yêu cầu vì khi k <= 0, hàm phải trả về danh sách rỗng.

Cách sửa:

if k <= 0:
    return []

Đặt điều kiện này ở đầu hàm cheapest(), trước khi sắp xếp và cắt danh sách.
## 6. Dùng sorted thay thế
Có thể sử dụng sorted() để sắp xếp danh sách theo giá vé:

ranked = sorted(trips, key=lambda t: t[1])

Hàm sorted() có tính ổn định nên giữ nguyên thứ tự ban đầu của các chuyến có cùng giá vé.

Tuy nhiên, bài yêu cầu tự cài đặt Merge Sort và không sử dụng sort() hoặc sorted(), vì vậy không được dùng cách này trong bài làm.
## 7. Độ phức tạp và ý tưởng khi k nhỏ
Thao tác

Độ phức tạp

Giải thích

Chia danh sách

O(log n) mức

Mỗi lần chia danh sách thành hai nửa

Trộn các phần tử

O(n) mỗi mức

Mỗi phần tử được xử lý khi trộn

Merge Sort

O(n log n)

Có log n mức, mỗi mức xử lý n phần tử

Lấy k mã chuyến

O(k)

Duyệt k phần tử đầu tiên

Tổng thể

O(n log n)

Chi phí sắp xếp chiếm ưu thế

Bộ nhớ phụ của Merge Sort là O(n) do cần danh sách tạm để trộn.

Nếu k rất nhỏ so với n, có thể sử dụng Heap có kích thước tối đa k để tìm k chuyến rẻ nhất, với độ phức tạp khoảng O(n log k). Cần lưu thêm vị trí ban đầu để xử lý các chuyến có cùng giá vé đúng thứ tự.
## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| | | |
