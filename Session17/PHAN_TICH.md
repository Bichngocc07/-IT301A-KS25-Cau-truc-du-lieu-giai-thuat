# Phân tích lỗi: màn hình thứ tự giao

## 1. Chạy tay mã hiện tại

| Lượt | codes_out | minutes_out |
|---|---|---|
  Ban đầu | ["LZ501", "LZ502", "LZ503", "LZ504", "LZ505"] | [42, 18, 35, 12, 27] |
| i = 0 | ["LZ501", "LZ502", "LZ503", "LZ504", "LZ505"] | [12, 18, 35, 42, 27] |
| i = 1 | ["LZ501", "LZ502", "LZ503", "LZ504", "LZ505"] | [12, 18, 35, 42, 27] |
| i = 2 | ["LZ501", "LZ502", "LZ503", "LZ504", "LZ505"] |[12, 18, 27, 42, 35] |
| i = 3 | ["LZ501", "LZ502", "LZ503", "LZ504", "LZ505"] | [12, 18, 27, 35, 42] |
## 2. Lỗi sửa dữ liệu gốc
Dòng gây lỗi:
minutes_out = minutes

Dòng này khiến minutes_out và minutes cùng tham chiếu đến một list. Khi sắp xếp minutes_out, dữ liệu gốc minutes cũng bị thay đổi.

Cách sửa:
minutes_out = minutes.copy()

codes gốc không bị thay đổi vì dòng codes_out = codes.copy() đã tạo một list mới.
## 3. Lỗi mã không đi cùng thời gian
Mã cũ chỉ đổi chỗ các phần tử trong minutes_out mà không đổi chỗ mã đơn tương ứng trong codes_out.

Cách sửa: Tại bước đổi chỗ B4, phải đổi chỗ cả hai list ở cùng vị trí:
codes_out[i], codes_out[min_index] = codes_out[min_index], codes_out[i]
minutes_out[i], minutes_out[min_index] = minutes_out[min_index], minutes_out[i]

Như vậy, mã đơn luôn đi cùng thời gian giao của nó.
## 4. Lỗi khi không có đơn
Trong hàm summary(), chương trình truy cập:
sorted_codes[0]
sorted_codes[-1]

Khi danh sách rỗng, việc truy cập phần tử đầu hoặc cuối gây lỗi IndexError.

Lỗi xảy ra ở hàm summary(), không phải delivery_board().

Cách sửa:
if len(codes) == 0:
    return "Không có đơn"
## 5. Danh sách lỗi và dữ liệu nhỏ nhất làm lộ lỗi

| Lỗi | Dòng | Dữ liệu làm lộ |
|---|---|---|
| Làm thay đổi dữ liệu gốc | minutes_out = minutes | codes = ["A", "B"], minutes = [2, 1] |
| Mã đơn không đi cùng thời gian | Chỉ đổi chỗ minutes_out, không đổi codes_out | codes = ["A", "B"], minutes = [2, 1] |
| Không xử lý danh sách rỗng | Truy cập sorted_codes[0] và sorted_codes[-1] | codes = [], minutes = [] |
## 6. Bộ nhớ phụ sau khi sửa
Sau khi sửa, chương trình tạo hai list mới:
- codes_out = codes.copy()
- minutes_out = minutes.copy()
Với n đơn hàng, mỗi list cần O(n) bộ nhớ. Tổng bộ nhớ phụ là O(n).

Có thể chấp nhận vì yêu cầu bài toán là giữ nguyên hai list gốc để màn hình khác tiếp tục sử dụng, nên cần tạo bản sao để sắp xếp an toàn.
## 7. Số phép so sánh và đổi chỗ với 2.000 đơn

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| codes = [], minutes = [] | ([], []); thông báo Không có đơn| ([], []); Không có đơn |
| codes = ["A"], minutes = [15] | (["A"], [15]) | (["A"], [15]) |
| codes = ["A", "B"], minutes = [20, 20] | (["A", "B"], [20, 20]) | (["A", "B"], [20, 20]) |
| codes = ["A", "B", "C"], minutes = [30, 20, 10] | (["C", "B", "A"], [10, 20, 30]) | (["C", "B", "A"], [10, 20, 30]) |
| codes = ["A", "B", "C"], minutes = [10, 20, 30] | (["A", "B", "C"], [10, 20, 30]) | (["A", "B", "C"], [10, 20, 30]) |