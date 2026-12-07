

 1. Phân tích Input/Output

| Phương thức | Đầu vào | Trả về (trường hợp thường) | Trả về trong các bẫy |
|---|---|---|---|
| `KitchenQueue(capacity)` | `int` > 0 | đối tượng hàng rỗng | capacity = 0, âm, số thực, chuỗi → `ValueError("Sức chứa phải là số nguyên dương")` |
| `enqueue(code)` | `str` (mã đơn) | `True` | Bẫy 1: hàng đầy → `False`, hàng giữ nguyên. Bẫy 2: dùng ô trống ở đầu vùng. Bẫy 3: hàng 1 chỗ vẫn đúng |
| `dequeue()` | không có | mã đơn đứng đầu (`str`) | Bẫy 1: hàng rỗng → `None`. Bẫy 4: ô vừa lấy được đặt về `None` |
| `peek()` | không có | mã đơn đứng đầu, không xóa | hàng rỗng → `None` |
| `size()` | không có | `int` số đơn đang chờ | hàng rỗng → `0` |
| `is_full()` | không có | `bool` | hàng đầy → `True` |
| `to_list()` | không có | `list` đơn từ đầu tới cuối hàng | hàng rỗng → `[]`; đơn đầu không ở ô 0 vẫn đúng thứ tự (Bẫy 2) |

 2. Thiết kế giải pháp

 Thông tin cần lưu thêm
- `_head`: chỉ số ô của đơn đứng đầu hàng.
- `_count`: số đơn đang chờ.

Chỉ cần hai số này là biết đơn đầu ở ô nào và đơn mới ghi vào ô nào, không phải dồn phần tử.
(`_data` luôn có đúng `capacity` ô, không thêm bớt.)

 Công thức
- Ô ghi đơn mới: `tail = (head + count) % capacity`
- Sau khi lấy đơn đầu: `head = (head + 1) % capacity`, `count = count - 1`
- Hàng rỗng khi `count == 0`, đầy khi `count == capacity`.

 "Quay về đầu vùng"
Khi `head + count` vượt quá ô cuối (`capacity - 1`), phép `% capacity` đưa chỉ số về lại đầu vùng.
Ví dụ capacity = 3: `(2 + 1) % 3 = 0`, tức sau ô 2 là ô 0. Vùng lưu trữ được coi như một vòng tròn.

 Vẽ vùng lưu trữ 3 ô qua từng bước của Bẫy 2
Ký hiệu: `[ô0, ô1, ô2]`, `head` là chỉ số đầu hàng.

| Bước | Thao tác | `_data` | head | count | Hàng (đầu → cuối) |
|---|---|---|---|---|---|
| 0 | Hàng rỗng | `[None, None, None]` | 0 | 0 | `[]` |
| 1 | Thêm A, B, C (đầy) | `[A, B, C]` | 0 | 3 | A, B, C |
| 2 | Lấy → A | `[None, B, C]` | 1 | 2 | B, C |
| 3 | Lấy → B | `[None, None, C]` | 2 | 1 | C |
| 4 | Thêm D: ô `(2+1)%3 = 0` | `[D, None, C]` | 2 | 2 | C, D |
| 5 | Thêm E: ô `(2+2)%3 = 1` | `[D, E, C]` | 2 | 3 | C, D, E |

Đơn mới D, E dùng chỗ trống ở đầu vùng, thứ tự vẫn là đơn cũ (C) trước, đơn mới (D, E) sau.

 3. So sánh với bản cũ dùng `list` và `pop(0)`

- `pop(0)` phải dịch mọi đơn còn lại lên một ô. Với hàng 50 chỗ đang đầy, mỗi lần lấy dịch 49 tham chiếu.
- Lấy 200.000 đơn: khoảng 200.000 × 49 = **9.800.000 tham chiếu phải dịch** (tối đa), và mỗi lần lấy tốn thời gian tỉ lệ với số đơn đang chờ nên chậm dần khi hàng dài.
- Bản vòng tròn: **0 tham chiếu phải dịch**. Mỗi lần lấy chỉ đổi `head` và `count`, thời gian như nhau dù hàng có bao nhiêu đơn.

 4. Nếu sau này hàng tự mở rộng khi đầy (như mảng động)

Khi chép sang vùng mới (ví dụ gấp đôi sức chứa), **không được chép nguyên vùng cũ** vì đơn đầu hàng có thể không ở ô 0 và hàng có thể đã quay vòng.
Phải chép theo thứ tự hàng: với `i` từ 0 đến `count - 1`, chép `old_data[(head + i) % old_capacity]` vào `new_data[i]`.
Sau đó đặt `head = 0`, giữ nguyên `count`, cập nhật `capacity` mới. Như vậy đơn đầu hàng nằm ở ô 0 của vùng mới và thứ tự đơn không đổi.

 5. Bộ dữ liệu thử


| # | Bẫy | Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|---|---|
| 1 | Cấu hình sai | `KitchenQueue(0)`, `(-1)`, `(2.5)`, `("5")` | `ValueError("Sức chứa phải là số nguyên dương")` | Đúng như mong đợi |
| 2 | Bẫy 1 | capacity 2: thêm A, B, C | `[True, True, False]`, hàng `['A', 'B']` | `[True, True, False]`, `['A', 'B']` |
| 3 | Bẫy 1 | capacity 2: `dequeue()`, `peek()` khi rỗng | `(None, None)` | `(None, None)` |
| 4 | Bẫy 2 | capacity 3: thêm A, B, C, lấy 2, thêm D, E | `[True, True]`, hàng `['C', 'D', 'E']`, `_data = ['D', 'E', 'C']` | `[True, True]`, `['C', 'D', 'E']`, `['D', 'E', 'C']` |
| 5 | Bẫy 3 | capacity 1: 5 lần (thêm i → `True`, thêm thêm → `False`, lấy → i) | tất cả đúng | `True` |
| 6 | Bẫy 4 | capacity 3: thêm A, B, C rồi lấy hết | `_data = [None, None, None]` | `[None, None, None]` |
| 7 | Bẫy 5 | capacity 50: 200.000 lượt thêm + lấy | dưới 1 giây, không dùng pop/insert/append/remove/del trên `_data` | 0,043 giây; không dùng các hàm trên `_data` |
| 8 | Kịch bản mẫu | `python hang_cho_vong.py` | 5 dòng đúng như đề | Đúng 5 dòng như đề |

 6. Độ phức tạp

| Thao tác | Thời gian |
|---|---|
| `enqueue` | O(1) |
| `dequeue` | O(1) |
| `peek` | O(1) |
| `size` | O(1) |
| `is_full` | O(1) |
| `to_list` | O(n), n = số đơn đang chờ (vì phải trả về list n phần tử) |

