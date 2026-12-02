# Phân tích và thiết kế: bảng xếp hạng Liên Quân

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem top k | `k_text` (str -> int dương) | Danh sách tối đa `k` dòng `<hạng>. <tên> - <điểm> điểm` (điểm cao trước; bằng điểm ai đăng ký trước đứng trước) | `k` không nguyên dương: `Lỗi: Số người phải là số nguyên dương`<br>Danh sách rỗng: `Danh sách người chơi đang trống.`<br>`k > len(players)`: in toàn bộ danh sách. |
| 2. Cập nhật điểm sau trận | `name` (str, không phân biệt hoa thường), `delta_text` (str -> int `-100..100`) | `<tên> có <điểm mới> điểm, hạng <h>/<n>.` (nếu trừ quá số điểm hiện có thì điểm về `0`) | Không có tên: `Lỗi: Không có người chơi <tên>`<br>Điểm ngoài `-100..100` hoặc không nguyên: `Lỗi: Điểm trận phải là số nguyên từ -100 đến 100` |
| 3. Tra cứu hạng | `name` (str, không phân biệt hoa thường) | `Hạng của <tên>: <h>/<n> (<điểm> điểm).` | Không có tên: `Không có người chơi <tên>` |
| 4. Đo so sánh bản cũ và bản mới | Không có (chọn `4`) | Bảng thời gian tra hạng (ms) và tỉ lệ tăng với `n = 500, 1000, 2000` | Không có bẫy nhập liệu. |
| 5. Thoát | Chọn `5` | `Đã khóa bảng xếp hạng. GG!` và kết thúc | Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Phân tích bản cũ

Gọi $n$ là số người chơi (`len(players)`), $k$ là số người cần lấy (với $k \le n$).

| Hàm | Việc làm | Số bước theo n | Big-O |
|---|---|---|---|
| `top_slow(players, k)` | Sao chép `pool = players[:]`, lặp $k$ lần; mỗi lần quét toàn bộ `pool` tìm người điểm cao nhất (`>`) rồi `pool.pop(best)` (dịch chuyển phần tử phía sau) | $\sum_{i=0}^{k-1} (n - i) \approx n \cdot k - \frac{k^2}{2}$; khi $k = n$ là $\frac{n(n+1)}{2}$ | $O(n \cdot k)$, trường hợp $k = n$ là $O(n^2)$ |
| `rank_slow(players, name)` | Gọi `top_slow(players, n)` để dựng **toàn bộ** bảng xếp hạng rồi duyệt tuyến tính tìm `name` | $\frac{n(n+1)}{2} + n$ | $O(n^2)$ |

**Vì sao tra hạng một người lại tốn như dựng cả bảng?** Vì `rank_slow` gọi `top_slow(players, len(players))` — dùng thuật toán chọn dần (Selection Sort) kèm `pop(best)` để sắp xếp toàn bộ $n$ người chơi chỉ để trả lời thứ hạng của duy nhất 1 người. Khi $n$ tăng gấp đôi, thời gian tăng gấp 4 lần ($O(n^2)$).

## 3. Thiết kế bản mới; bằng điểm

- **`top_fast(players, k)`:**
  - Nếu `k <= 0` hoặc `players` rỗng thì trả về `[]`.
  - Dùng `sorted(players, key=lambda player: player[1], reverse=True)[:k]`.
  - **Vì sao bằng điểm vẫn đúng thứ tự:** Hàm `sorted()` trong Python dùng thuật toán **Timsort** có **tính ổn định (stable)** ngay cả khi `reverse=True`. Khi hai người chơi có cùng điểm, người đứng trước trong danh sách đăng ký gốc (`players`) luôn được giữ đứng trước trong kết quả. Đồng thời `sorted()` tạo list mới nên không làm thay đổi danh sách gốc.
- **`rank_fast(players, name)`:**
  - Không sắp xếp, chỉ cần 2 lượt duyệt tuyến tính $O(n)$:
    1. Tìm chỉ số `target_idx` và điểm `target_score` của người chơi `name` (không phân biệt hoa thường, bỏ khoảng trắng hai đầu). Không thấy thì trả về `None`.
    2. Khởi tạo `rank = 1`. Duyệt qua mọi `(idx, player)` trong `players`: nếu `player[1] > target_score` **hoặc** (`player[1] == target_score` và `idx < target_idx`) thì tăng `rank += 1`.
  - **Vì sao bằng điểm vẫn đúng thứ tự:** Điều kiện `score == target_score and idx < target_idx` đếm đúng những người cùng điểm nhưng đăng ký sớm hơn (có chỉ số nhỏ hơn trong danh sách gốc), khớp hoàn toàn với quy tắc của `rank_slow`.

## 4. Big-O và số đo

- `top_fast`: thời gian $O(n \log n)$, bộ nhớ phụ $O(n)$.
- `rank_fast`: thời gian $O(n)$, bộ nhớ phụ $O(1)$.

Phiên bản Python, máy đo: Python 3.14.6 trên Windows.

| n | Bản cũ (ms) | Bản mới (ms) |
|---|---|---|
| 500 | 4.4 | 0.05 |
| 1.000 | 18.7 (x4.2) | 0.09 (x1.9) |
| 2.000 | 70.8 (x3.8) | 0.18 (x2.0) |

## Nghiên cứu mở rộng

Chạy `nghien_cuu.py` trên 200.000 số nguyên (lấy giá trị nhỏ nhất trong 5 lần đo bằng `timeit.repeat`):

| Dữ liệu 200.000 số | Thời gian `sorted` (ms) |
|---|---|
| Ngẫu nhiên | 28.76 |
| Đã xếp | 1.71 |
| Xếp ngược | 2.19 |
| Đã xếp, đảo 1% | 4.61 |

Tính ổn định và Timsort:
- **Tính ổn định (stability):** Một thuật toán sắp xếp được gọi là ổn định nếu hai phần tử có khóa so sánh bằng nhau luôn giữ nguyên thứ tự tương đối như trong danh sách ban đầu. `top_fast` bắt buộc cần tính ổn định vì đề quy định: *bằng điểm thì ai đăng ký trước xếp trước*. Minh họa từ `nghien_cuu.py`: với `[['An', 2000], ['Bình', 2500], ['Chi', 2000], ['Dũng', 2500], ['Em', 2000]]`, sau `sorted(..., key=lambda p: p[1], reverse=True)` kết quả là `[['Bình', 2500], ['Dũng', 2500], ['An', 2000], ['Chi', 2000], ['Em', 2000]]` — cả nhóm 2500 (`Bình` trước `Dũng`) và nhóm 2000 (`An`, `Chi`, `Em`) đều giữ đúng thứ tự gốc.
- **Vì sao Timsort rất nhanh trên dữ liệu gần như đã xếp:** Timsort là thuật toán lai giữa **Merge Sort** và **Insertion Sort**. Nó chủ động phát hiện các đoạn con đã có thứ tự tăng dần hoặc giảm dần tự nhiên (gọi là *natural runs*; đoạn giảm dần được đảo ngược lại trong $O(\text{len})$), mở rộng các đoạn quá ngắn bằng Insertion Sort rồi trộn (merge) chúng lại. Nhờ vậy, trên mảng đã xếp hoặc xếp ngược, Timsort chỉ cần 1 lượt duyệt $O(n)$ (`1.71 ms` và `2.19 ms`), còn trên mảng đã xếp đảo 1% chỉ có rất ít đoạn cần trộn nên cũng chỉ mất `4.61 ms` — nhanh hơn gấp ~6 lần so với mảng ngẫu nhiên (`28.76 ms`).

Nguồn đã đọc:

1. Python Documentation — Sorting Techniques (Sort Stability and Complex Sorts): https://docs.python.org/3/howto/sorting.html#sort-stability-and-complex-sorts
2. CPython `Objects/listsort.txt` (Tim Peters' description of Timsort): https://github.com/python/cpython/blob/main/Objects/listsort.txt
