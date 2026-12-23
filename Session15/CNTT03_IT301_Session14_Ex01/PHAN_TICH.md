# Phân tích lỗi: tra cước chuyến đi

## 1. Chạy tay kịch bản (mã hiện tại)

| Lệnh | Ô 6 | Ô 3 |
|---|---|---|
| | | |

## 2. Chạy tay get("CX0028") với mã hiện tại
get("CX0028") tính được vị trí ô là 3.
Hàm lấy danh sách các cặp trong ô 3.
Hàm chỉ kiểm tra cặp đầu tiên ["CX0017", 230000].
Mã CX0017 không bằng CX0028.
Hàm không kiểm tra cặp thứ hai ["CX0028", 61000].
Hàm chạy đến return None.
## 3. Chuyến nào tra được trong cùng một ô
Với mã hiện tại, chuyến được thêm đầu tiên vào mỗi ô sẽ tra được vì hàm get chỉ kiểm tra cặp đầu tiên.
Các chuyến được thêm sau vào cùng ô sẽ không tra được vì hàm không duyệt các cặp còn lại.
Ví dụ:
Ô 3: CX0017 tra được, CX0028 không tra được.
Ô 6: CX0001 tra được, CX0009 không tra được.
## 4. Dòng làm default bị bỏ qua
Dòng sai trong hàm get:
return None
Dòng sửa:
return default
Ngoài ra, cần dùng vòng lặp để duyệt toàn bộ các cặp trong ô:
for pair in bucket:
    if pair[0] == code:
        return pair[1]
return default
## 5. if fare: và chuyến 0 đồng
Sau khi sửa hàm get, chuyến CX0009 trả về cước 0.
Tuy nhiên, hàm fare_message vẫn báo không tìm thấy vì điều kiện if fare: coi số 0 là giá trị False.
Các giá trị khác cũng bị Python coi là False gồm:
None
False
"" (chuỗi rỗng)
[] (danh sách rỗng)
{} (từ điển rỗng)
Cách sửa:
if fare is not None:
    return "Chuyến " + code + ": " + money(fare) + "đ"
return "Không tìm thấy chuyến " + code
## 6. Hai cách phân biệt 0 đồng với không có
Cách 1: Kiểm tra fare is None
fare = ledger.get(code)
if fare is not None:
    # Chuyến tồn tại
Cách 2: Sử dụng default = -1
fare = ledger.get(code, -1)
if fare != -1:
    # Chuyến tồn tại
So sánh:
Cách 1 an toàn hơn vì chỉ xem None là không tìm thấy. Nếu sau này có cước âm do hoàn tiền, giá trị âm vẫn được nhận diện là chuyến hợp lệ.
Cách 2 có thể nhầm nếu cước thực tế bằng -1 đồng. Vì vậy nên sử dụng cách 1.
## 7. Chi phí duyệt cả ô
Việc duyệt tất cả các cặp trong ô là cần thiết để xử lý va chạm chính xác.
Với hàm băm phân bố đều và hệ số tải α = 0,5:
Tra cứu không thành công: trung bình khoảng 0,5 cặp.
Tra cứu thành công: trung bình khoảng 1,25 cặp, nếu các khóa được thêm theo thứ tự ngẫu nhiên.
Vì vậy, việc duyệt cả ô không làm chậm đáng kể khi hệ số tải thấp và hàm băm phân bố đều.
Độ phức tạp trung bình của get là O(1), trường hợp xấu nhất là O(n).
## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| | | |
