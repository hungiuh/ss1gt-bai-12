# PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP

## 1. Phân tích Input/Output

### Hàm normalize(complexity)

- Input: Chuỗi biểu diễn độ phức tạp.
- Output: Trả về chuỗi Big-O chuẩn nếu được hỗ trợ, ngược lại trả về None.
- Xử lý khoảng trắng, chữ hoa, chữ thường và ký tự bình phương.

Ví dụ:
- " o(log N) " → "O(log n)".
- "O( n log n )" → "O(n log n)".
- "O(n²)" → "O(n^2)".
- "O(n^3)" → None.

### Hàm estimate_steps(complexity, n)

- Input: Chuỗi độ phức tạp và số nguyên n.
- Output: Số bước ước lượng, tối thiểu là 1.
- Nếu độ phức tạp không hỗ trợ hoặc n không dương thì trả về None.

Cách tính:
- O(1): 1.
- O(log n): Số lần chia đôi n cho đến khi còn 1.
- O(n): n.
- O(n log n): n nhân số lần chia đôi.
- O(n^2): n nhân n.

### Hàm growth_ratio(complexity, n1, n2)

- Input: Độ phức tạp và hai số lượng dữ liệu n1, n2.
- Output: Tỷ lệ số bước của n2 so với n1, làm tròn 1 chữ số thập phân.
- Nếu một trong hai kết quả không hợp lệ thì trả về None.

Ví dụ:
- O(n²), từ 1.000 lên 10.000: 100.0.
- O(log n), từ 1.000 lên 10.000: 1.4.

### Hàm fits_window(complexity, n, steps_per_second, seconds)

- Input: Độ phức tạp, số lượng dữ liệu, tốc độ xử lý và thời gian cho phép.
- Output: Thông báo báo cáo có kịp thời gian hay không.
- Nếu không hỗ trợ độ phức tạp hoặc n không dương thì trả về thông báo lỗi tương ứng.

## 2. Các bước chuẩn hóa normalize

Thực hiện theo thứ tự:

1. Xóa khoảng trắng hai đầu.
2. Chuyển ký tự ² thành ^2.
3. Xóa toàn bộ khoảng trắng bên trong.
4. Chuyển chữ thường thành chữ thường thống nhất.
5. Chuyển chữ o đầu chuỗi thành O.
6. So sánh với danh sách SUPPORTED.

Ví dụ:

- " o(log N) "
  - Xóa khoảng trắng hai đầu: "o(log N)"
  - Chuyển chữ thường: "o(log n)"
  - Xóa khoảng trắng: "o(logn)"
  - Chuẩn hóa chữ O: "O(logn)"
  - Kết quả: "O(log n)" theo danh sách chuẩn.

- "O( n log n )"
  - Xóa khoảng trắng: "O(nlogn)"
  - Chuẩn hóa chữ thường: "o(nlogn)"
  - Chuẩn hóa chữ O: "O(nlogn)"
  - Nhận diện dạng tương ứng: "O(n log n)".

- "O(n²)"
  - Thay ² bằng ^2: "O(n^2)"
  - Kết quả: "O(n^2)".

## 3. Mã giả estimate_steps

1. Chuẩn hóa chuỗi độ phức tạp bằng normalize.
2. Nếu không hỗ trợ hoặc n <= 0 thì trả về None.
3. Nếu là O(1), trả về 1.
4. Nếu là O(log n), lấy kết quả từ halvings(n).
5. Nếu là O(n), trả về n.
6. Nếu là O(n log n), lấy n nhân halvings(n).
7. Nếu là O(n^2), lấy n nhân n.
8. Đảm bảo kết quả tối thiểu bằng 1.
9. Trả về số bước.

Cần sử dụng lại hàm halvings để đảm bảo cách tính số lần chia đôi thống nhất, tránh sai lệch khi tự tính log bằng số thực.

## 4. Phân tích growth_ratio

Với O(n), số bước chính là n nên tỷ lệ tăng luôn bằng n2 / n1.

Ví dụ: từ 1.000 lên 10.000 thì tỷ lệ là 10.

Với O(log n), số bước chỉ tăng theo số lần chia đôi. Khi n tăng nhiều lần, số lần chia đôi chỉ tăng thêm một lượng nhỏ.

Ví dụ: từ 1.000 lên 10.000, số bước tăng từ 9 lên 13, tỷ lệ khoảng 1.4.

## 5. Phân tích độ phức tạp

- Hàm halvings có độ phức tạp O(log n) vì mỗi lần lặp chia n cho 2.
- Hàm estimate_steps có độ phức tạp O(log n) trong trường hợp tổng quát vì chỉ cần gọi halvings tối đa một lần.
- Các phép tính O(n²) chỉ là phép nhân hai số nguyên, không tạo vòng lặp chạy n² lần.

Vì vậy, khi tính O(n²) với n = 2.000.000, chương trình chỉ thực hiện một phép nhân và trả về 4.000.000.000.000. Nó vẫn chạy gần như tức thì.

## 6. Kết luận

Công cụ sử dụng bảng độ phức tạp để ước lượng số bước thay vì thực sự chạy thuật toán.

Giải pháp giúp nhóm hạ tầng dự đoán thời gian xử lý, so sánh mức tăng dữ liệu và xác định báo cáo có phù hợp với khung giờ 2 tiếng hay không.