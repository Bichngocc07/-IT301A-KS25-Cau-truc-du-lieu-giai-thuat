# Phân tích lỗi: kiểm tra dấu ngoặc trong mẫu tin nhắn

## 1. matches của mã hiện tại; viết lại
matches("{", "]") → True.
Viết lại: Chỉ trả về True khi đúng ba cặp (), [], {}.
## 2. Chạy tay mẫu thiếu dấu đóng

| Ký tự | Ngăn xếp sau ký tự |
|---|---|
| ( | ["("] |
| { | ["(", "{"] |
| } | ["("] |
## 3. Chạy tay mẫu đóng thừa; cách sửa
Mẫu: Hoàn tiền) cho đơn {ma_don}
Dòng gây lỗi: top = stack.pop().
Lý do: Ngăn xếp rỗng nhưng vẫn gọi pop(), gây lỗi IndexError.
Cách sửa: if not stack: return False.
## 4. Ba kiểu sai và ba dòng xử lý

| Kiểu sai | Dòng xử lý |
|---|---|
| Lệch cặp | if not matches(top, ch): return False |
| Đóng thừa | if not stack: return False |
| Mở thừa | return len(stack) == 0 |

## 5. Số lần push, pop; Big-O
Push tối đa: n lần.
Pop tối đa: n lần.
Thời gian: O(n).
Bộ nhớ phụ: O(n).
## 6. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| "" | True | Đạt |
| ([)] | False | Đạt |
| )( | False | Đạt |
| ({[]}) | True | Đạt |
| ((( | True | Đạt |
