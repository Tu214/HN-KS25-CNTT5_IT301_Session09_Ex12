# Phân tích và thiết kế: sản phẩm đã xem gần đây

## 1. Input / Output

| Phương thức | Đầu vào | Trả về / tác dụng | Trong các bẫy |
|---|---|---|---|
| `RecentlyViewed(limit)` | `limit: int` | Tạo đối tượng với deque rỗng có `maxlen = limit` | Bẫy 5: `limit` là `0`, `-1`, `2.5`, `"3"` (không phải `int` hoặc nhỏ hơn 1) thì báo `ValueError("Giới hạn phải là số nguyên dương")` |
| `view(product)` | `product: str` | Không trả về gì (`None`). Mã được `strip()` và `upper()`, rồi đứng đầu danh sách | Bẫy 1: mã đã có thì được đưa lên đầu, độ dài không đổi, không trùng. Bẫy 2: `"sp01"` và `" SP01 "` là một sản phẩm; `""`, `"   "` bị bỏ qua, danh sách không đổi. Bẫy 3: `limit = 1` thì chỉ còn sản phẩm vừa xem. Khi đầy, sản phẩm cũ nhất bị bỏ |
| `items` | không có | `list[str]`, mới nhất trước (bản sao, sửa list này không ảnh hưởng đối tượng) | Chưa xem gì hoặc vừa `clear`: `[]` |
| `set_limit(limit)` | `limit: int` | Không trả về gì. Giảm giới hạn thì giữ các sản phẩm **mới nhất**; tăng thì giữ nguyên danh sách và cho phép dài thêm | Bẫy 4: giảm từ 4 xuống 2 giữ 2 sản phẩm mới nhất; tăng lên 3 rồi xem thêm thì dài tới 3. Bẫy 5: `limit` sai thì báo `ValueError` giống trên và danh sách giữ nguyên |
| `clear` | không có | Không trả về gì. Xóa hết lịch sử, giữ nguyên giới hạn hiện tại | Xem tiếp sau `clear` thì danh sách bắt đầu lại từ đầu với giới hạn hiện tại |

## 2. Đầu nào là mới nhất; maxlen bỏ phía nào

Chọn **đầu trái** (`appendleft`) là mới nhất; đầu phải là cũ nhất. Khi `deque` có `maxlen` và đã đầy, thêm vào đầu nào thì `maxlen` tự bỏ phần tử ở **đầu đối diện**. Ở đây thêm bằng `appendleft` nên phần tử bị bỏ là phần tử ở bên phải, đúng là sản phẩm **cũ nhất**.

Nếu thêm nhầm phía (dùng `append`, thêm vào bên phải nhưng vẫn coi bên trái là mới nhất), `maxlen` sẽ bỏ phần tử bên trái, tức là bỏ **đúng sản phẩm mới nhất**: lỗi mà Lesson 04, mục 4.2 cảnh báo. Danh sách `items()` cũng sẽ ra thứ tự ngược.

## 3. Các bước của view; chạy tay

Các bước của `view(product)`:

1. `code = product.strip().upper()`.
2. Nếu `code` rỗng: thoát, không đổi gì.
3. Nếu `code` đã có trong deque: `remove(code)` để gỡ bản cũ (phải gỡ **trước** khi thêm, để không có mã trùng và không bị đẩy nhầm sản phẩm khác ra khỏi danh sách).
4. `appendleft(code)`. Nếu deque đã đầy thì `maxlen` tự bỏ phần tử bên phải (cũ nhất).

Chạy tay ví dụ mục 2.3, giới hạn 3 (viết mới nhất bên trái):

| Lượt xem | Danh sách sau lượt |
|---|---|
| `SP01` | `['SP01']` |
| `sp02` | `['SP02', 'SP01']` |
| `' SP03 '` | `['SP03', 'SP02', 'SP01']` |
| `SP04` (đầy, `SP01` bị bỏ) | `['SP04', 'SP03', 'SP02']` |
| `SP02` (đã có: gỡ rồi thêm lên đầu) | `['SP02', 'SP04', 'SP03']` |
| `'   '` (rỗng: bỏ qua) | `['SP02', 'SP04', 'SP03']` |

## 4. set_limit

`maxlen` của deque không đổi được sau khi tạo, nên `set_limit` **tạo deque mới** với `maxlen` mới và chép sản phẩm sang:

1. Kiểm tra `limit` trước; sai thì báo lỗi ngay, chưa sửa gì nên danh sách giữ nguyên.
2. `self._items = deque(islice(self._items, limit), maxlen=limit)`.

Phải dùng `islice` lấy `limit` phần tử **đầu** (bên trái, mới nhất). Nếu viết `deque(self._items, maxlen=limit)`, deque mới sẽ giữ `limit` phần tử **cuối** (bên phải), tức là giữ nhầm các sản phẩm cũ nhất. Ví dụ `['D','C','B','A']` với `limit = 2` phải ra `['D','C']`, không phải `['B','A']`. Tăng giới hạn thì `islice` lấy hết, danh sách giữ nguyên và deque mới cho phép dài thêm.

## 5. Bộ dữ liệu thử

Kết quả mong đợi được tính tay trước, kết quả chạy thật lấy từ bài làm.

| Dữ liệu | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| Bẫy 1 và giới hạn: `limit = 3`, xem `A, B, C, D` | `['D', 'C', 'B']` | `['D', 'C', 'B']` |
| Bẫy 1: `limit = 3`, xem `A, B, C, A` | `['A', 'C', 'B']` | `['A', 'C', 'B']` |
| Bẫy 2: xem `"sp01"`, `" SP01 "`, `"   "`, `""` | `['SP01']` | `['SP01']` |
| Bẫy 3: `limit = 1`, xem `A, B` | `['B']` | `['B']` |
| Bẫy 4: `limit = 4`, xem `A,B,C,D`; `set_limit(2)` | `['D', 'C']` | `['D', 'C']` |
| Bẫy 4: tiếp theo `set_limit(3)`, xem `E`, `F` | `['F', 'E', 'D']` | `['F', 'E', 'D']` |
| Bẫy 5: `RecentlyViewed(0)`, `(-1)`, `(2.5)`, `("3")` | mỗi lần báo `ValueError("Giới hạn phải là số nguyên dương")` | đúng như vậy cả 4 lần |
| Bẫy 5: `limit = 3`, xem `A, B`; `set_limit(0)` | báo `ValueError`, danh sách vẫn là `['B', 'A']` | báo `ValueError`, danh sách `['B', 'A']` |
| Bẫy 5: `limit = 20`, 200.000 lượt xem `SP{k % 50}` | `['SP49', 'SP48']` ở đầu, xong dưới 2 giây | `['SP49', 'SP48']`, khoảng 0,06 giây |
| `clear`: `limit = 2`, xem `A`, `clear()`, xem `B` | `[]` rồi `['B']` | `[]` rồi `['B']` |

Ngoài ra `python xem_gan_day.py` in đúng 8 dòng của kịch bản mẫu và `pytest -q` báo 8 test đều qua.

## 6. Độ phức tạp

N là giới hạn (số sản phẩm tối đa).

| Phương thức | Big-O thời gian | Lý do |
|---|---|---|
| `view` | O(N) | Kiểm tra `code in deque` so sánh tối đa N phần tử; `remove` cũng tối đa N; `appendleft` và việc `maxlen` bỏ phần tử cuối đều O(1). Phần tốn nhất là kiểm tra có sẵn |
| `items` | O(N) | Chép N phần tử sang list |
| `set_limit` | O(N) | Chép tối đa N phần tử sang deque mới |
| `clear` | O(N) | Xóa N phần tử |

Kiểm tra "đã có" trên deque phải so sánh lần lượt từ một đầu, tối đa N phép so sánh (không có chỉ mục như `set` hay `dict`). Chấp nhận được vì N nhỏ (mặc định 20), nên mỗi lượt xem chỉ tốn vài chục phép so sánh, không làm chậm việc mở trang. Đó cũng là lý do test dùng giới hạn 20 cho 200.000 lượt xem: tổng khoảng 200.000 × 20 = 4 triệu phép so sánh, xong trong chưa đến 0,1 giây. Nếu N cỡ hàng chục nghìn thì 200.000 lượt xem sẽ lên tới hàng tỉ phép so sánh và quá giờ.

**So với list và `insert(0, ...)`:** mỗi lượt xem với list phải dời toàn bộ các phần tử hiện có sang phải, O(N) cho riêng `insert(0, ...)`, rồi còn phải tự `pop()` khi vượt giới hạn và tự kiểm tra có sẵn, cũng O(N). Với deque, `appendleft` là O(1) và `maxlen` tự bỏ phần tử cũ nhất, nên chỉ còn phần kiểm tra có sẵn là O(N). Vì N nhỏ nên chênh lệch thực tế không lớn, nhưng deque vẫn gọn hơn (không phải tự cắt danh sách, không dời phần tử) và giữ chi phí O(1) ở cả hai đầu, nên Lesson 04 khuyên dùng deque cho kiểu "cửa sổ trượt" này.