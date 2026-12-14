
# PHÂN TÍCH LỖI: BỎ BÀI HÁT KHỎI DANH SÁCH PHÁT ZING MP3

## 1. Sau lệnh remove("ZM003"), tail đang trỏ tới node nào?

Sau khi gọi remove("ZM003"), tail vẫn trỏ tới node ZM003 vì hàm remove cũ chỉ thay đổi liên kết của node đứng trước mà không cập nhật tail.

Node ZM003 đã bị gỡ khỏi danh sách, nhưng tail vẫn giữ tham chiếu tới node này.

## 2. add_last("ZM004") nối bài mới vào node nào? Vì sao head không thấy ZM004?

Lệnh add_last("ZM004") thực hiện:

    self.tail.next = node

Vì tail vẫn trỏ tới ZM003 nên ZM004 được nối vào sau node ZM003.

Tuy nhiên, ZM003 đã bị tách khỏi danh sách bắt đầu từ head. Vì vậy, khi duyệt từ head, chương trình không thể đi tới ZM004.

## 3. Cần thêm lệnh gì để tail đúng khi xóa node cuối?

Cần thêm:

    self.tail = prev

Đặt trong trường hợp tìm thấy node cần xóa, sau khi xác định node đó chính là tail.

Nhờ vậy, tail sẽ trỏ tới node đứng ngay trước node vừa bị xóa.

## 4. Vòng lặp remove bắt đầu so sánh từ node nào? Vì sao remove("ZM001") trả về False?

Vòng lặp cũ bắt đầu kiểm tra từ prev.next, tức node thứ hai trong danh sách.

Do đó, node đầu tiên ZM001 không được kiểm tra. Khi tìm ZM001, chương trình không tìm thấy nên trả về False.

## 5. Đoạn mã xử lý riêng trường hợp xóa node đầu

    if self.head.value == code:
        self.head = self.head.next

        if self.head is None:
            self.tail = None

        self.size -= 1
        return True

Cần xử lý riêng vì node đầu không có node đứng trước. Nếu xóa node duy nhất thì cả head và tail phải trở thành None.

## 6. remove_first thiếu những việc gì?

a. Khi xóa node duy nhất:

Sau khi dời head sang node tiếp theo, head trở thành None. Cần cập nhật tail = None để hai con trỏ cùng phản ánh danh sách rỗng.

b. Cập nhật size:

Cần giảm size đi 1 sau mỗi lần xóa thành công bằng lệnh:

    self.size -= 1

## 7. Vì sao remove_first cuối cùng báo AttributeError? Cần kiểm tra gì và báo lỗi nào?

Khi danh sách đã rỗng, head bằng None. Code cũ truy cập self.head.value nên gây AttributeError.

Cần kiểm tra đầu phương thức:

    if self.head is None:
        raise IndexError("danh sách phát đang trống")

IndexError phù hợp vì ứng dụng đang yêu cầu lấy phần tử đầu tiên khi danh sách không còn phần tử.

## 8. Điều gì xảy ra nếu gọi remove("ZM001") trên danh sách rỗng với mã hiện tại?

Vì head bằng None, lệnh prev = self.head khiến prev bằng None.

Ngay sau đó, chương trình kiểm tra prev.next. Việc truy cập next của None gây AttributeError.

Cần kiểm tra danh sách rỗng trước vòng lặp và trả về False.

## 9. Kết luận

Khi xóa node trong danh sách liên kết đơn cần cập nhật đầy đủ head, tail và size.

- Xóa node đầu: cập nhật head.
- Xóa node cuối: cập nhật tail về node đứng trước.
- Xóa node duy nhất: đặt cả head và tail bằng None.
- Xóa thành công: giảm size đi 1.
- Phát khi danh sách rỗng: báo IndexError.

Sau khi sửa, các thao tác xóa vẫn có độ phức tạp O(1) với remove_first và O(n) với remove vì remove phải tìm node cần xóa.
