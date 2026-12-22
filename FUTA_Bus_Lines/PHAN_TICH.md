# PHÂN TÍCH LỖI – FUTA BUS LINES

## 1. Chạy tay mã cũ

Quy ước: A = app, Q = counter. Các mã trong bảng đại diện cho tuple giờ và mã tương ứng: V512 (07:05), V430 (07:20), V601 (08:00), V108 (07:05), V220 (07:40), V305 (09:10). Trạng thái danh sách ghi sau mỗi vòng.

| Vòng | Cặp so sánh | A còn lại | Q còn lại | result |
|---|---|---|---|---|
| Ban đầu | — | V512, V430, V601 | V108, V220, V305 | [] |
| 1 | (07:05,V512) <= (07:05,V108): Sai | V512, V430, V601 | V220, V305 | V108 |
| 2 | (07:05,V512) <= (07:40,V220): Đúng | V430, V601 | V220, V305 | V108, V512 |
| 3 | (07:20,V430) <= (07:40,V220): Đúng | V601 | V220, V305 | V108, V512, V430 |
| 4 | (08:00,V601) <= (07:40,V220): Sai | V601 | V305 | V108, V512, V430, V220 |
| 5 | (08:00,V601) <= (09:10,V305): Đúng | [] | V305 | V108, V512, V430, V220, V601 |

While dừng vì app rỗng. Cả hai vòng for cuối đều duyệt app rỗng, không thêm gì. Counter vẫn chứa V305.

## 2. Lỗi so sánh tuple

Python so giờ trước, nếu bằng nhau thì so mã vé theo thứ tự từ điển. V108 nhỏ hơn V512 nên khách quầy được chọn sai quy định. Sửa thành `app[i][0] <= counter[j][0]`, chỉ so giờ và ưu tiên ứng dụng khi bằng nhau.

## 3. Lỗi bỏ sót phần còn lại

Vòng `for time, code in app` thứ hai phải duyệt phần còn lại của counter. Khi quầy hết trước, lỗi bỏ sót vé quầy không xuất hiện vì quầy không còn vé; tuy nhiên mã cũ lại thêm trùng các vé ứng dụng còn lại do duyệt app hai lần. Sau khi sửa, duyệt app[i:] và counter[j:].

## 4. Lỗi thay đổi đầu vào và hiệu năng

`app.pop(0)` và `counter.pop(0)` xóa trực tiếp phần tử đầu. App bị xóa 3 vé, counter bị xóa 2 vé nên báo cáo còn 0 và 1. V305 còn lại vì app hết ngay sau khi lấy V601, while dừng trước khi lấy V305.

Với list dài n, pop(0) phải dịch n-1 phần tử, tốn O(n). Lặp nhiều lần có thể tốn O((m+n)^2) trong trường hợp xấu nhất. Thay bằng hai chỉ số:

```python
i = j = 0
while i < len(app) and j < len(counter):
    if app[i][0] <= counter[j][0]:
        result.append(app[i][1])
        i += 1
    else:
        result.append(counter[j][1])
        j += 1
```

## 5. Đối chiếu các bước thuật toán

Theo cách đánh số: B1 khởi tạo kết quả và chỉ số; B2 kiểm tra hai nguồn còn phần tử; B3 so sánh và chọn; B4 thêm kết quả và tăng chỉ số; B5 nối phần còn lại. Lỗi tuple thuộc B3; lỗi pop(0) thuộc B4 (đồng thời thiếu chỉ số ở B1); lỗi lặp app thuộc B5. B2 về ý tưởng vẫn đúng. Đây là cách quy chiếu B1–B5 theo mô tả đề bài, do đề không cung cấp bảng đánh số gốc của Lesson 01.

## 6. Số phép so sánh và độ phức tạp

Sau khi sửa, 5 cặp giờ được so: 07:05/07:05, 07:20/07:05, 07:20/07:40, 08:00/07:40, 08:00/09:10. V305 được nối trực tiếp, không cần so thêm.

Với m vé ứng dụng và n vé quầy, thời gian O(m+n), tối đa m+n-1 phép so sánh giờ nếu cả hai nguồn không rỗng. Bộ nhớ O(m+n) gồm kết quả và các lát cắt còn lại. Hai list đầu vào không bị thay đổi.

## 7. Đổi ưu tiên sang khách quầy

Xóa đúng ký tự `=` trong `<=` để thành `<`. Khi giờ bằng nhau, nhánh else sẽ chọn khách quầy.

## 8. Bốn bộ dữ liệu thử thực tế

### TH1: Một nguồn rỗng

- app: `[]`
- counter: `[('06:00', 'Q1')]`
- Mong đợi: `['Q1']`
- Kết quả thật: `['Q1']`
- Đầu vào giữ nguyên: Có. **ĐẠT**.

### TH2: Cùng giờ ở đầu

- app: `[('06:00', 'A9')]`
- counter: `[('06:00', 'Q1')]`
- Mong đợi: `['A9', 'Q1']`
- Kết quả thật: `['A9', 'Q1']`
- Đầu vào giữ nguyên: Có. **ĐẠT**.

### TH3: Quầy còn nhiều vé

- app: `[('05:00', 'A1')]`
- counter: `[('06:00', 'Q1'), ('07:00', 'Q2'), ('08:00', 'Q3')]`
- Mong đợi: `['A1', 'Q1', 'Q2', 'Q3']`
- Kết quả thật: `['A1', 'Q1', 'Q2', 'Q3']`
- Đầu vào giữ nguyên: Có. **ĐẠT**.

### TH4: Ứng dụng còn nhiều vé

- app: `[('06:00', 'A1'), ('07:00', 'A2'), ('08:00', 'A3')]`
- counter: `[('05:00', 'Q1')]`
- Mong đợi: `['Q1', 'A1', 'A2', 'A3']`
- Kết quả thật: `['Q1', 'A1', 'A2', 'A3']`
- Đầu vào giữ nguyên: Có. **ĐẠT**.


## 9. Kết quả kiểm thử pytest

```text
...... [100%]
6 passed in 0.08s
```
