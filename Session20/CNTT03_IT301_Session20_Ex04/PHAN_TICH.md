# Phân tích và thiết kế: bảng kê bưu phẩm Viettel Post

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem các bưu cục | Không có | In số thứ tự, tên bưu cục và số bưu phẩm của từng bưu cục |Không có bưu cục thì không có dòng dữ liệu để in|
| 2. Nhận bưu phẩm | Số bưu cục (int), mã bưu phẩm (str), giờ nhận (str, HH:MM) | Đã nhận <mã> tại bưu cục <tên> | Bưu cục phải từ 1 đến <k>; Mã bưu phẩm phải có dạng VP và 4 chữ số; Mã bưu phẩm đã có: <mã>; Giờ phải có dạng HH:MM từ 06:00 đến 21:00; Giờ nhận không được sớm hơn bưu phẩm cuối của bưu cục (<giờ>) |
| 3. Xem bảng kê chung | Không có | In danh sách bưu phẩm theo giờ nhận tăng dần và dòng Tổng <n> bưu phẩm, <c> phép so sánh | Không có bưu phẩm thì in bảng kê rỗng, tổng 0 bưu phẩm và 0 phép so sánh |
| 4. Xem bưu phẩm trong khung giờ | Giờ bắt đầu (str), giờ kết thúc (str) | In các bưu phẩm có giờ nhận nằm trong khoảng từ giờ bắt đầu đến giờ kết thúc, tính cả hai đầu | Giờ bắt đầu không được muộn hơn giờ kết thúc; Không có bưu phẩm trong khung giờ này |
| 5. Thoát | Không có | Kết thúc chương trình | Không có |

## 2. Luồng chương trình
Khởi tạo danh sách các bưu cục bằng make_offices(). Mỗi bưu phẩm có dạng (giờ nhận, mã bưu phẩm). Danh sách của từng bưu cục đã được sắp xếp theo giờ nhận tăng dần.

Hiển thị menu chính gồm 5 chức năng.

Đọc lựa chọn của người dùng:

Chọn 1: duyệt các bưu cục, in tên và số lượng bưu phẩm.

Chọn 2: nhập số bưu cục, mã bưu phẩm và giờ nhận. Kiểm tra lần lượt theo đúng thứ tự yêu cầu. Nếu hợp lệ, thêm bưu phẩm vào cuối danh sách của bưu cục tương ứng.

Chọn 3: gọi hàm trộn lần lượt các danh sách bưu cục, in bảng kê chung và tổng số phép so sánh.

Chọn 4: nhập giờ bắt đầu và giờ kết thúc, kiểm tra khung giờ rồi lọc các bưu phẩm thỏa mãn điều kiện.

Chọn 5: kết thúc chương trình.

Lựa chọn khác: thông báo lựa chọn không hợp lệ và quay lại menu.

Nếu dữ liệu nhập sai, bắt lỗi và in thông báo bắt đầu bằng Lỗi:.

Sau mỗi chức năng, quay lại menu chính nếu người dùng chưa chọn thoát.

Thứ tự kiểm tra khi nhận bưu phẩm:

Kiểm tra số bưu cục có nằm trong khoảng từ 1 đến k hay không.

Kiểm tra mã bưu phẩm có đúng dạng VP và 4 chữ số hay không.

Kiểm tra mã bưu phẩm đã tồn tại ở bất kỳ bưu cục nào chưa.

Kiểm tra giờ nhận có đúng định dạng HH:MM và nằm trong khoảng 06:00 đến 21:00 hay không.

Kiểm tra giờ nhận có sớm hơn bưu phẩm cuối của bưu cục được chọn hay không.

Phải kiểm tra theo đúng thứ tự trên. Ví dụ, nếu số bưu cục sai đồng thời mã và giờ cũng sai thì phải báo lỗi số bưu cục trước.
## 3. Trộn lần lượt: giải thuật, lưu đồ, chạy tay
a. Giải thuật

Sử dụng thuật toán trộn hai danh sách đã được sắp xếp (Merge).

Khởi tạo danh sách kết quả rỗng và biến đếm phép so sánh bằng 0.

Lấy danh sách bưu phẩm của bưu cục đầu tiên làm kết quả ban đầu, nhưng phải tạo bản sao để không làm thay đổi dữ liệu gốc.

Lần lượt lấy danh sách của từng bưu cục tiếp theo để trộn với danh sách kết quả hiện tại.

Dùng hai chỉ số i, j lần lượt duyệt hai danh sách.

Khi cả hai danh sách vẫn còn phần tử, tăng biến đếm mỗi lần thực hiện so sánh giờ nhận.

Phần tử có giờ nhận nhỏ hơn hoặc bằng được đưa vào danh sách kết quả trước.

Khi một danh sách hết phần tử, nối toàn bộ phần còn lại của danh sách kia vào kết quả.

Tiếp tục cho đến khi đã trộn hết các bưu cục.

Trả về danh sách mới và tổng số phép so sánh.

Không sử dụng sort() hoặc sorted() vì yêu cầu bài là tự cài đặt phép trộn.
## 4. Quy định cùng giờ
Khi hai bưu phẩm có cùng giờ nhận, bưu phẩm thuộc bưu cục đứng trước trong danh sách bưu cục phải được giữ trước.

Khi trộn hai danh sách, sử dụng điều kiện so sánh giờ nhận nhỏ hơn hoặc bằng (<=):

Nếu giờ của phần tử bên trái nhỏ hơn giờ bên phải: lấy phần tử bên trái.

Nếu hai giờ bằng nhau: vẫn lấy phần tử bên trái.

Nếu giờ bên phải nhỏ hơn: lấy phần tử bên phải.

Ví dụ:

Cầu Giấy có VP1001 lúc 07:10.

Hà Đông có VP1002 lúc 07:10.

Do Cầu Giấy đứng trước Hà Đông nên kết quả phải là VP1001 trước VP1002.

Nếu sử dụng điều kiện < thay vì <=, khi hai giờ bằng nhau, phần tử bên phải sẽ được lấy trước. Điều này làm sai quy định thứ tự bưu cục.

Đây là tính chất ổn định (stable) của thuật toán trộn: các phần tử có cùng khóa giờ nhận vẫn giữ đúng thứ tự ưu tiên ban đầu.
## 5. Chi phí khi có k bưu cục
Gọi:

k: số lượng bưu cục.

n: tổng số bưu phẩm của tất cả bưu cục.

n_i: số bưu phẩm của bưu cục thứ i.

Khi trộn hai danh sách đã sắp xếp, mỗi phép trộn có độ phức tạp thời gian tối đa là tổng số phần tử của hai danh sách được trộn.