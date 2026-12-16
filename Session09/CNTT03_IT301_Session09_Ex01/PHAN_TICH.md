# Phân tích lỗi: chồng thùng hàng trên kệ

## 1. Chạy tay kịch bản (mã hiện tại)

| Thao tác | _items sau thao tác | Trả về |
|---|---|---|
| push("TH01")| ["TH01"] | Không có |
| push("TH02") | ["TH01", "TH02"] | Không có |
| push("TH03") | ["TH01", "TH02", "TH03"] | Không có |
| peek() | ["TH01", "TH02", "TH03"] | TH01 |
| pop() | ["TH02", "TH03"] | TH01 |
| peek() | ["TH02", "TH03"] | TH02 |
| pop() | ["TH03"] | TH02 |
| pop() | [] | TH03 |
| peek() | [] | IndexError: list index out of range |

## 2. Đỉnh ở đầu hay cuối list; push và pop
Mã hiện tại đặt đỉnh ở đầu list vì pop() sử dụng pop(0) và peek() truy cập _items[0].
push() dùng append() để thêm thùng vào cuối list.
pop() dùng pop(0) để lấy thùng ở đầu list.
Hai thao tác không làm việc ở cùng một đầu nên không đảm bảo nguyên tắc LIFO (vào sau, ra trước).
Cách sửa: đặt đỉnh ở cuối list, sử dụng append() để thêm, pop() để lấy và _items[-1] để xem thùng trên cùng.
## 3. Số tham chiếu dịch; Big-O trước và sau khi sửa
Với chồng n thùng:
Trước khi sửa, mỗi lần pop(0) phải dịch chuyển n - 1 tham chiếu ở lần lấy đầu tiên.
Lấy hết chồng phải dịch chuyển tổng cộng: (n - 1) + (n - 2) + ... + 1 = n(n - 1)/2 tham chiếu.
Sau khi sửa, pop() ở cuối list không phải dịch chuyển các phần tử còn lại.
## 4. peek trên chồng rỗng
Phương thức peek() hiện tại truy cập _items[0] mà không kiểm tra chồng có rỗng hay không.
Khi chồng rỗng, Python báo IndexError: list index out of range, không đúng thông báo yêu cầu.
Cách sửa: kiểm tra is_empty() trước. Nếu chồng rỗng thì báo IndexError("ngăn xếp rỗng"), nếu không thì trả về _items[-1].
## 5. Các thứ tự lấy ra có thể với 3 thùng
| STT | Thứ tự lấy ra | Ví dụ thao tác |
| 1 | TH01 → TH02 → TH03 | Push 01, Pop 01, Push 02, Pop 02, Push 03, Pop 03 | 
| 2 | TH01 → TH03 → TH02 | Push 01, Pop 01, Push 02, Push 03, Pop 03, Pop 02 |
| 3 | TH02 → TH01 → TH03 | Push 01, Push 02, Pop 02, Pop 01, Push 03, Pop 03 |
| 4 | TH02 → TH03 → TH01 | Push 01, Push 02, Pop 02, Push 03, Pop 03, Pop 01 |
| 5 | TH03 → TH02 → TH01 | Push 01, Push 02, Push 03, Pop 03, Pop 02, Pop 01 |
## 6. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| Chồng rỗng | pop() và peek() đều báo IndexError("ngăn xếp rỗng")| Đạt |
| Chồng 1 thùng TH01 | peek() trả về TH01, pop() trả về TH01, chồng rỗng | Đạt |
| Push sau khi đã pop | Push TH01, pop TH01, push TH02; peek() trả về TH02 | Đạt |
| Peek liên tiếp hai lần | Push TH01, push TH02; hai lần peek() đều trả về TH02, chồng không thay đổi | Đạt |