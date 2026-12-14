
# PHÂN TÍCH LỖI: LỊCH SỬ NGHE NHẠC ZING MP3

## 1. Sau bốn lệnh add_last, prev của ZM004 và ZM002 là gì?

Trong code hiện tại, hàm add_last chỉ cập nhật next mà không cập nhật prev.

Vì vậy:
- prev của ZM004 là None.
- prev của ZM002 là None.

## 2. Vì sao duyệt xuôi đủ bốn bài, còn duyệt ngược chỉ được một bài?

Duyệt xuôi bắt đầu từ head và đi theo next. Các liên kết next đã được thiết lập đúng nên chương trình hiển thị đủ bốn bài.

Duyệt ngược bắt đầu từ tail và đi theo prev. Do prev của các node chưa được cập nhật nên từ ZM004, chương trình gặp None ngay lập tức và chỉ hiển thị một bài.

## 3. Trong add_last cần thêm dòng nào, ở nhánh nào?

Cần thêm dòng:

    node.prev = self.tail

Đặt trong nhánh else, trước dòng:

    self.tail = node

Vì cần gán prev của node mới bằng tail cũ. Nếu cập nhật tail trước thì sẽ mất tham chiếu đến node cuối cũ.

## 4. Sửa add_last nhưng chưa sửa remove_first thì "Bài đứng trước bài cũ nhất" in ra gì?

Sau khi sửa add_last, các liên kết prev đã chính xác.

Tuy nhiên, remove_first cũ chỉ cập nhật head mà không xóa liên kết prev của head mới.

Vì vậy, sau khi bỏ ZM001, head mới là ZM002 nhưng head.prev vẫn trỏ tới ZM001.

Dòng "Bài đứng trước bài cũ nhất" sẽ in ra một đối tượng Node, không phải None.

## 5. Trong remove_first cần thêm lệnh gì?

Sau khi cập nhật head, nếu danh sách vẫn còn phần tử thì cần thêm:

    self.head.prev = None

Lệnh này xóa liên kết ngược từ head mới về node vừa bị bỏ.

## 6. Với lịch sử chỉ có một bài, head và tail sau remove_first cũ là gì?

Ban đầu:
- head trỏ tới ZM010.
- tail trỏ tới ZM010.

Sau khi gọi remove_first cũ:
- head = None.
- tail vẫn trỏ tới node ZM010.

Cần kiểm tra nếu head sau khi cập nhật bằng None thì phải đặt:

    self.tail = None

Như vậy, cả head và tail đều phản ánh đúng danh sách rỗng.

## 7. Vì sao gọi remove_first trên lịch sử trống báo AttributeError?

Khi lịch sử rỗng, head bằng None.

Code cũ truy cập:

    self.head.value

Do None không có thuộc tính value nên phát sinh AttributeError.

Cần kiểm tra ngay đầu phương thức:

    if self.head is None:
        raise IndexError("lịch sử nghe đang trống")

IndexError phù hợp vì người dùng đang yêu cầu lấy bài khỏi một lịch sử không có phần tử.

## 8. Vì sao chương trình không báo lỗi nhưng kết quả vẫn sai? Phát hiện bằng cách nào?

Chương trình không báo lỗi vì các thao tác gán con trỏ vẫn hợp lệ về mặt cú pháp. Tuy nhiên, các liên kết prev, next, head và tail không phản ánh đúng cấu trúc danh sách.

Đây là lỗi logic.

Có thể phát hiện bằng cách:
- Kiểm tra duyệt xuôi từ head.
- Kiểm tra duyệt ngược từ tail.
- Kiểm tra prev của head phải là None.
- Kiểm tra next của tail phải là None.
- Kiểm tra head và tail đều là None khi danh sách rỗng.
- Kiểm tra size sau mỗi thao tác.
- Chạy pytest để kiểm tra các trường hợp thêm, xóa và danh sách chỉ có một node.

## 9. Kết luận

Danh sách liên kết đôi cần duy trì đồng thời hai chiều liên kết.

- Khi thêm cuối: cập nhật node.prev và tail.next.
- Khi xóa đầu: cập nhật head và đặt head.prev = None nếu còn node.
- Khi xóa node duy nhất: đặt cả head và tail bằng None.
- Khi xóa thành công: giảm size đi 1.
- Khi xóa trên danh sách rỗng: báo IndexError.

Độ phức tạp:
- add_last: O(1), vì có tail nên không cần duyệt danh sách.
- remove_first: O(1), vì chỉ cập nhật một số liên kết ở đầu danh sách.
