# PHÂN TÍCH VÀ THIẾT KẾ: HÀNG ĐỢI THANH TOÁN MOMO

## 1. Input / Output

| **Chức năng** | **Dữ liệu nhập (kiểu)** | **Kết quả khi hợp lệ** | **Thông báo trong các bẫy** |
|---|---|---|---|
| 1. Xem hàng đợi | Không có | Hiển thị mã yêu cầu, số điện thoại, số tiền của từng yêu cầu và tổng số yêu cầu đang chờ. | Nếu hàng đợi trống, thông báo số yêu cầu đang chờ bằng 0. |
| 2. Gửi yêu cầu | Số điện thoại (str), số tiền (int) | Kiểm tra dữ liệu, tạo mã YC tiếp theo và thêm yêu cầu vào cuối hàng đợi. | Điện thoại không đủ 10 chữ số hoặc không bắt đầu bằng 0: `Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`. Số tiền không phải số nguyên hoặc nằm ngoài khoảng 1.000–50.000.000: `Lỗi: Số tiền phải là số nguyên từ 1.000 đến 50.000.000`. |
| 3. Xử lý yêu cầu | Số lượng k (int) | Lấy và xử lý k yêu cầu đầu hàng bằng `popleft()`, theo đúng thứ tự gửi. | k không phải số nguyên dương: thông báo lỗi. Hàng đợi trống: không thực hiện lấy phần tử. Nếu k lớn hơn số yêu cầu, xử lý toàn bộ yêu cầu còn lại. |
| 4. Đo ba cách cài đặt | Không có dữ liệu nhập. Sử dụng n = 20.000, 40.000, 80.000. | Đo thời gian lấy hết hàng đợi bằng list, LinkedQueue và deque. Đo bộ nhớ list và deque với 80.000 phần tử. | Nếu xảy ra lỗi đo, không làm chương trình bị dừng đột ngột. |
| 5. Thoát | Lựa chọn 5 (int) | Kết thúc chương trình. | Lựa chọn ngoài phạm vi 1–5: thông báo lựa chọn không hợp lệ và quay lại menu. |

## 2. Luồng chương trình

### 2.1. Khởi tạo

- Khởi tạo hàng đợi mẫu bằng `make_queue()` với 4 yêu cầu thanh toán.
- Khởi tạo đối tượng `PaymentQueue` sử dụng `collections.deque` để lưu trữ các yêu cầu.
- Khởi tạo mã yêu cầu tiếp theo dựa trên dữ liệu ban đầu.

### 2.2. Luồng xử lý chính

1. Hiển thị menu chức năng.
2. Nhận lựa chọn từ người dùng.
3. Sử dụng `match-case` để xác định chức năng.
4. Thực hiện chức năng tương ứng.
5. Nếu dữ liệu nhập không hợp lệ, thông báo lỗi và quay lại menu.
6. Nếu người dùng chọn chức năng 5, kết thúc chương trình.

### 2.3. Luồng gửi yêu cầu thanh toán

1. Nhập số điện thoại và số tiền.
2. Kiểm tra số điện thoại:
   - Phải có đúng 10 chữ số.
   - Ký tự đầu tiên phải là số 0.
3. Kiểm tra số tiền:
   - Phải là số nguyên.
   - Giá trị nằm trong khoảng từ 1.000 đến 50.000.000.
4. Nếu dữ liệu hợp lệ, tạo mã yêu cầu mới.
5. Thêm yêu cầu vào cuối hàng đợi bằng `append()`.
6. Nếu dữ liệu không hợp lệ, thông báo lỗi và không thêm yêu cầu.

### 2.4. Luồng xử lý yêu cầu

1. Nhập số lượng yêu cầu cần xử lý k.
2. Kiểm tra k phải là số nguyên dương.
3. Kiểm tra hàng đợi có dữ liệu hay không.
4. Lặp tối đa k lần:
   - Lấy yêu cầu đầu hàng bằng `popleft()`.
   - Hiển thị yêu cầu được xử lý.
5. Nếu hàng đợi hết dữ liệu trước khi đủ k lần, kết thúc vòng lặp.

### 2.5. Luồng đo hiệu năng

1. Tạo ba hàng đợi độc lập gồm list, LinkedQueue và deque.
2. Khởi tạo dữ liệu trước khi bắt đầu tính giờ.
3. Sử dụng `time.perf_counter()` để ghi nhận thời điểm bắt đầu và kết thúc.
4. Lấy hết phần tử trong từng hàng đợi.
5. Tính thời gian thực hiện bằng mili giây.
6. Lặp lại với n = 20.000, 40.000 và 80.000.
7. Sử dụng `sys.getsizeof()` để đo bộ nhớ của list và deque có 80.000 phần tử.

## 3. Thời gian

### 3.1. Phân tích độ phức tạp

| **Cách** | **Lấy một phần tử (Big-O)** | **Lấy hết n phần tử (Big-O)** |
|---|---|---|
| list.pop(0) | O(n) | O(n²) |
| LinkedQueue | O(1) | O(n) |
| deque.popleft | O(1) | O(n) |

**Giải thích:**

- **list.pop(0):** Khi xóa phần tử đầu tiên, các phần tử còn lại phải dịch chuyển sang trái một vị trí. Vì vậy, một lần lấy có độ phức tạp O(n). Lấy hết n phần tử có độ phức tạp O(n²).
- **LinkedQueue:** Sử dụng danh sách liên kết. Khi lấy phần tử đầu, chỉ cần cập nhật con trỏ `front` sang node tiếp theo. Do đó, một lần dequeue có độ phức tạp O(1), lấy hết n phần tử là O(n).
- **deque.popleft:** Deque được thiết kế để thêm và xóa phần tử ở hai đầu hiệu quả. Một lần popleft có độ phức tạp O(1), lấy hết n phần tử là O(n).

### 3.2. Kết quả đo thực tế

Phiên bản Python: ....................................

Máy đo: ....................................

| **n** | **list.pop(0) (ms)** | **LinkedQueue (ms)** | **deque (ms)** |
|---|---:|---:|---:|
| 20.000 | ... | ... | ... |
| 40.000 | ... | ... | ... |
| 80.000 | ... | ... | ... |

**Nhận xét khi n tăng gấp đôi:**

- List: Thời gian có xu hướng tăng khoảng 4 lần do độ phức tạp O(n²).
- LinkedQueue: Thời gian có xu hướng tăng khoảng 2 lần do độ phức tạp O(n).
- Deque: Thời gian có xu hướng tăng khoảng 2 lần do độ phức tạp O(n).

Các tỷ lệ trên mang tính lý thuyết; kết quả thực tế có thể khác do phần cứng, phiên bản Python và chi phí thực thi.

## 4. Bộ nhớ

Sử dụng `sys.getsizeof()` để đo dung lượng bộ nhớ của list và deque chứa 80.000 phần tử.

| **Cấu trúc dữ liệu** | **Số phần tử** | **Bộ nhớ (byte)** |
|---|---:|---:|
| List | 80.000 | ... |
| Deque | 80.000 | ... |

**Nhận xét:**

- List lưu trữ các tham chiếu đến đối tượng trong một vùng mảng động liên tục.
- Deque sử dụng các khối bộ nhớ liên kết với nhau, cho phép thêm và xóa hiệu quả ở hai đầu.
- Dung lượng bộ nhớ của deque có thể lớn hơn hoặc nhỏ hơn list tùy thuộc vào cách cấp phát bộ nhớ và phiên bản Python.
- `sys.getsizeof()` chỉ đo dung lượng trực tiếp của đối tượng container, không tính toàn bộ bộ nhớ của các đối tượng mà nó tham chiếu đến.

### So sánh LinkedQueue và deque

| **Tiêu chí** | **LinkedQueue** | **deque** |
|---|---|---|
| Tốc độ lấy phần tử đầu | O(1) | O(1) |
| Tốc độ thêm cuối | O(1) | O(1) |
| Bộ nhớ | Mỗi node cần lưu dữ liệu và con trỏ | Lưu dữ liệu theo các khối bộ nhớ |
| Triển khai | Phải tự xây dựng Node, front, rear, size | Có sẵn trong thư viện collections |
| Bảo trì | Phải tự xử lý các trường hợp rỗng, một node và cập nhật con trỏ | Dễ sử dụng, ít mã nguồn và ít lỗi triển khai hơn |

## 5. Kết luận

Qua phân tích và đo hiệu năng, có thể thấy `list.pop(0)` không phù hợp với hệ thống có số lượng yêu cầu thanh toán lớn vì thao tác xóa đầu danh sách phải dịch chuyển các phần tử còn lại, dẫn đến độ phức tạp O(n²) khi lấy hết hàng đợi.

`LinkedQueue` và `deque` đều có độ phức tạp O(1) cho thao tác lấy một phần tử đầu hàng và O(n) cho việc xử lý toàn bộ hàng đợi.

Tuy nhiên, `LinkedQueue` yêu cầu tự quản lý node và các con trỏ liên kết, làm tăng công sức triển khai và bảo trì. Trong khi đó, `collections.deque` đã được Python tối ưu sẵn, có tốc độ tốt và cách sử dụng đơn giản.

**Vì vậy, lựa chọn `collections.deque` là phù hợp nhất cho hệ thống hàng đợi thanh toán MoMo**, đặc biệt trong giờ cao điểm khi số lượng yêu cầu có thể lên đến hàng chục nghìn.
