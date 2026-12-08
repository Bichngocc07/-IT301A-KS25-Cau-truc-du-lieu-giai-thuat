# Phân tích lỗi: số tháng tiết kiệm "Heo đất"

## 1. Chạy tay ví dụ 5 tháng

| Tầng | balance | Gọi tiếp | Giá trị trả về |
|---|---|---|---|
| 1 | 1.000.000 | 1.800.000 | None |
  2   1.800.000   2.600.000   None
  3   2.600.000   3.400.000   None
Tầng trả về None và lý do; vì sao lỗi là TypeError:
Tầng 6 trả về 0. Các tầng từ 1 đến 5 đều trả về None vì lời gọi đệ quy không có từ khóa return.

Vì sao lỗi là TypeError:
Do hàm không trả về kết quả đệ quy nên Python nhận giá trị None. Khi thực hiện phép cộng None + 1, chương trình phát sinh lỗi TypeError.

## 2. Điều kiện balance == goal và cơ sở đúng

## 3. Góp 0đ: kiểm tra cần thêm
Khi monthly = 0, số dư không tăng sau mỗi lần gọi đệ quy. Hàm không thể tiến đến trường hợp cơ sở và gây RecursionError.
Cần thêm điều kiện:
if monthly <= 0: return None
Đặt sau điều kiện kiểm tra số dư đã đạt mục tiêu.
## 4. Số tầng với mục tiêu 100 triệu; vì sao vẫn RecursionError
Với mục tiêu 100.000.000đ và góp 50.000đ/tháng:
100.000.000 / 50.000 = 2.000 tháng.
Nếu sử dụng đệ quy cần khoảng 2.001 tầng gọi tính cả lời gọi ban đầu.
Python mặc định giới hạn độ sâu đệ quy khoảng 1.000 tầng nên chương trình vẫn gây RecursionError dù đã sửa các lỗi khác.
## 5. Cách vòng lặp; so sánh bộ nhớ phụ

| Cách | Bộ nhớ phụ |
|---|---|
| Đệ quy | O(n), mỗi lần gọi tạo một khung trên call stack |
| Vòng lặp | O(1), chỉ sử dụng một số biến lưu số dư và số tháng |

## 6. Vì sao không dùng sys.setrecursionlimit(100000)
Không nên tăng giới hạn đệ quy quá cao vì có thể làm tăng bộ nhớ call stack, gây quá tải hoặc khiến chương trình gặp lỗi nghiêm trọng.
Sử dụng vòng lặp là giải pháp an toàn và tiết kiệm bộ nhớ hơn.
