# Bài 12 – Hợp nhất nhật ký vé FUTA

## 1. Input/Output

- `merge_logs(log_a, log_b)`: hai list tuple gồm bốn chuỗi (thời điểm, mã giao dịch, loại, mã vé), đã xếp theo thời điểm. Trả tuple (list bản ghi mới, int số bản trùng). Trùng mã chỉ giữ lần đầu; cùng giờ ưu tiên A; khi một bên hết vẫn lọc bên còn lại; cả hai rỗng trả ([], 0). Không sửa đầu vào.
- `valid_tickets(log)`: list tuple đã hợp nhất; trả (list mã vé hiệu lực theo thứ tự bán, list chuỗi cảnh báo). Bán hợp lệ thêm vé, hủy hợp lệ xóa vé; bán trùng, hủy vé không hiệu lực và loại lạ chỉ sinh cảnh báo. Rỗng trả ([], []). Vé bán lại sau khi hủy được đưa về cuối.
- `report(log_a, log_b)`: đầu vào như merge_logs; trả list chuỗi gồm dòng tổng và các cảnh báo theo thứ tự. Rỗng trả một dòng tổng với ba số 0. Các bản trùng không được tính hai lần; giao dịch bất thường vẫn tính vào tổng giao dịch nhưng không đổi số vé hiệu lực.

## 2. Giải thuật

B1. Khởi tạo i = j = dropped = 0, merged = [], seen = set().

B2. Nếu cả hai bên đã hết, trả kết quả.

B3. Nếu B hết hoặc A chưa hết và thời điểm A <= B, lấy A[i], tăng i; ngược lại lấy B[j], tăng j.

B4. Nếu mã giao dịch nằm trong seen, tăng dropped; nếu chưa có, thêm mã vào seen và bản ghi vào merged.

B5. Quay lại B2.

Không thể chỉ so với bản ghi ngay trước vì hai bản cùng mã có thể bị ngăn cách bởi giao dịch khác cùng thời điểm, hoặc xuất hiện trong phần đuôi. Set lưu toàn bộ mã đã gặp, tra cứu trung bình O(1).

### Lưu đồ

```mermaid
flowchart TD
 S([Bắt đầu]) --> I[Khởi tạo i, j, seen, merged, dropped]
 I --> C{Còn bản ghi?}
 C -- Không --> E([Trả merged, dropped])
 C -- Có --> D{B hết hoặc A còn và giờ A <= B?}
 D -- Có --> A[Lấy A và tăng i]
 D -- Không --> B[Lấy B và tăng j]
 A --> F{Mã đã gặp?}
 B --> F
 F -- Có --> G[Tăng dropped]
 F -- Không --> H[Thêm mã vào seen và bản ghi vào merged]
 G --> C
 H --> C
```

## 3. Chạy tay

Chỉ số i, j tính từ 0, ghi trước khi lấy bản ghi.

| i | j | Bản ghi lấy | Quyết định |
|---|---|---|---|
|0|0|A G01|Giữ|
|1|0|B G01|Bỏ|
|1|1|A G02|Giữ|
|2|1|B G03|Giữ|
|2|2|A G04|Giữ|
|3|2|B G04|Bỏ|
|3|3|B G05|Giữ|
|3|4|A G06|Giữ|
|4|4|B G07|Giữ|

Kết quả: G01, G02, G03, G04, G05, G06, G07; bỏ 2. Vé hiệu lực V102, V103; cảnh báo G05, G06, G07.

## 4. Bộ dữ liệu thử

Ký hiệu A, B là dữ liệu mẫu trong nhat_ky_ve.py. Kết quả mong đợi được xác định theo quy tắc trước khi chạy các ca bổ sung.

| Đầu vào | Bẫy | Mong đợi | Chạy thật |
|---|---|---|---|
|A, B|1, 2, 4|G01,G02,G03,G04,G05,G06,G07; bỏ 2|G01,G02,G03,G04,G05,G06,G07; bỏ 2|
|[], B[:2]|3|G01,G03; bỏ 0|G01,G03; bỏ 0|
|[], []|3|rỗng; bỏ 0|rỗng; bỏ 0|
|A[:1], B[:1] + B[:1]|1, 3|G01; bỏ 2|G01; bỏ 2|
|A[:2], B[1:2]|2|G01,G02,G03; bỏ 0|G01,G02,G03; bỏ 0|
|valid_tickets trên A, B đã trộn|4|V102,V103; 3 cảnh báo G05,G06,G07|V102,V103; 3 cảnh báo G05,G06,G07|
|A lớn (48121), B lớn (47980)|5|Dưới 2 giây, không đổi đầu vào, bảo toàn số bản ghi|0.0533 giây; giữ 57670, bỏ 38431; đầu vào nguyên vẹn|

Kiểm thử công khai: 5 passed (0,21 giây cho toàn bộ bộ test trên môi trường kiểm tra). Thời gian có thể khác trên máy khác.

## 5. Độ phức tạp

- merge_logs: mỗi bản ghi được lấy đúng một lần, tra set trung bình O(1), tổng O(n+m) thời gian kỳ vọng. Với u mã khác nhau, bộ nhớ phụ O(u) cho set, tối đa O(n+m); list kết quả cũng O(u). Hai con trỏ và biến đếm O(1).
- Nối rồi sorted: cần O(n+m) bộ nhớ cho danh sách nối, sắp xếp tổng quát O((n+m) log(n+m)) trường hợp xấu nhất. Python Timsort có thể tận dụng hai đoạn đã xếp và đạt O(n+m) trên dữ liệu này, nhưng vẫn cần bước lọc trùng; trộn trực tiếp rõ ràng và không cần gọi sorted.
- valid_tickets: dùng dict giữ thứ tự chèn, tra/thêm/xóa trung bình O(1). Với k giao dịch, thời gian kỳ vọng O(k), bộ nhớ O(k) tối đa gồm vé hiệu lực và cảnh báo. Nếu dùng list để tìm và xóa vé, có thể mất O(k²); dict đã khắc phục vấn đề đó.
