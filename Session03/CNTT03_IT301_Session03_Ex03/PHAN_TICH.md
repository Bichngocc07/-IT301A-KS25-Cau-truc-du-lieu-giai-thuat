
## 1. Phân tích lỗi reverse_code

Với `reverse_code("ABC")`:

- reverse_code("ABC")
- reverse_code("BC")
- reverse_code("C")
- reverse_code("")

Khi quay lui:
- reverse_code("") trả về ""
- reverse_code("C") trả về "C"
- reverse_code("BC") trả về "BC"
- reverse_code("ABC") trả về "ABC"

Nguyên nhân: Code cũ ghép `code[0]` vào trước kết quả đệ quy nên chuỗi không bị đảo.

Cách sửa: Ghép kết quả đệ quy trước, sau đó mới thêm ký tự đầu: `reverse_code(code[1:]) + code[0]`.

## 2. Phân tích lỗi is_symmetric

Với `is_symmetric("7887")`:

- is_symmetric("7887"): so sánh 7 và 7, bằng nhau.
- is_symmetric("88"): so sánh 8 và 8, bằng nhau.
- is_symmetric(""): code cũ truy cập code[0] và code[-1], gây IndexError.

Nguyên nhân: Hàm chỉ kiểm tra chuỗi có độ dài 1, chưa xử lý chuỗi rỗng.

## 3. Vì sao 121 vẫn đúng?

- is_symmetric("121"): so sánh 1 và 1.
- is_symmetric("2"): chuỗi có một ký tự nên trả về True.

Thử mã "123": hai đầu là 1 và 3 khác nhau nên trả về False.

## 4. Sửa trường hợp cơ sở

Sửa điều kiện:

`if len(code) <= 1:`

Kết quả kiểm tra:
- is_symmetric(""): True
- is_symmetric("11"): True
- is_symmetric("12"): False

## 5. Ba câu hỏi kiểm tra đệ quy

### Hàm reverse_code

1. Trường hợp cơ sở: Chuỗi rỗng trả về chuỗi rỗng.
2. Ghép kết quả: Đảo phần còn lại rồi thêm ký tự đầu vào cuối.
3. Tiến về cơ sở: Mỗi lần gọi giảm độ dài chuỗi đi 1 ký tự.

### Hàm is_symmetric

1. Trường hợp cơ sở: Chuỗi rỗng hoặc một ký tự trả về True.
2. Ghép kết quả: Nếu ký tự đầu và cuối khác nhau trả về False; nếu bằng nhau thì kiểm tra phần giữa.
3. Tiến về cơ sở: Mỗi lần gọi giảm độ dài chuỗi đi 2 ký tự.

## 6. Số lần gọi đệ quy

- reverse_code với chuỗi dài k: k + 1 lần gọi.
- is_symmetric với chuỗi dài k: tối đa floor(k/2) + 1 lần gọi nếu đối xứng.

Với chuỗi dài 5.000 ký tự:
- reverse_code: 5.001 lần gọi.
- is_symmetric: tối đa 2.501 lần gọi.

