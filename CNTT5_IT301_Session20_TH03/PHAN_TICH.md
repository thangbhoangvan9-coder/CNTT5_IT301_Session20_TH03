# Phân tích và thiết kế: lọc sản phẩm theo giá Nguyễn Kim

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| :--- | :--- | :--- | :--- |
| 1. Xem danh mục | Không có (chọn `1`) | Danh sách `k. <mã> \| <tên> \| <giá>` + `Có <n> sản phẩm` | Danh mục rỗng: `Có 0 sản phẩm` |
| 2.1. Lọc trong khoảng `[từ, đến]` | `low: int`, `high: int` (qua `check_price`, `0..200000000`) | Các sản phẩm có `low <= giá <= high` + `Có <n> sản phẩm` | `low > high`: `Lỗi: Khoảng giá không hợp lệ: <từ> - <đến>`; khoảng rỗng: `Có 0 sản phẩm`; giá sai: `Lỗi: Giá phải là số nguyên từ 0 đến 200000000` |
| 2.2. Lọc dưới mức giá | `price: int` (qua `check_price`) | Các sản phẩm có `giá < price` + `Có <n> sản phẩm` | Không có / giá sai: `Có 0 sản phẩm` hoặc `Lỗi: Giá phải là số nguyên từ 0 đến 200000000` |
| 2.3. Lọc từ mức giá trở lên | `price: int` (qua `check_price`) | Các sản phẩm có `giá >= price` + `Có <n> sản phẩm` | Không có / giá sai: `Có 0 sản phẩm` hoặc `Lỗi: Giá phải là số nguyên từ 0 đến 200000000` |
| 3. Gợi ý theo ngân sách | `budget: int` (qua `check_price`) | `Vừa túi tiền nhất: ...` và `Rẻ nhất vượt ngân sách: ...` | Thiếu một đầu hoặc danh mục rỗng: in `không có` ở phía tương ứng |
| 4. Thêm sản phẩm | `price_text: str`, `code: str`, `name: str` | Chuẩn hóa mã thành chữ hoa; in `Đã thêm <mã> ở vị trí <i>` (`i` tính từ 1) | Sai giá / mã / trùng mã / tên dài/rỗng: in đúng `Lỗi: <thông báo>` và không thêm |
| 5. Thoát | Chọn `5` | In `Danh mục có <n> sản phẩm. Tạm biệt!` rồi kết thúc vòng lặp `main()` | Nhập sai menu chính/phụ: báo lỗi và quay lại menu tương ứng |

## 2. Luồng chương trình và menu phụ

1. `main()` khởi tạo `catalog = make_catalog()` và `codes = {item[1] for item in catalog}`.
2. Vòng lặp menu chính (`show_menu()`):
   - `1`: `show_rows(catalog)`.
   - `2`: gọi `filter_menu(catalog)`.
   - `3`: đọc ngân sách qua `check_price`, gọi `suggest(catalog, budget)`, in hai dòng gợi ý (dùng `không có` nếu `None`).
   - `4`: đọc giá, mã, tên; gọi `add_product(catalog, codes, price_text, code, name)`; bắt `ValueError` in `Lỗi: ...`; thành công in `Đã thêm <mã> ở vị trí <pos + 1>`.
   - `5`: thoát vòng lặp.
   - Khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.
3. Mỗi lần vào menu phụ `filter_menu(catalog)`, chọn và thực hiện một thao tác lọc rồi quay về menu chính:
   - `1`: nhập `Giá từ`, `Giá đến` -> `in_range(catalog, low, high)` -> `show_rows`.
   - `2`: nhập `Giá tối đa` -> `below(catalog, price)` -> `show_rows`.
   - `3`: nhập `Giá tối thiểu` -> `at_least(catalog, price)` -> `show_rows`.
   - `4`: quay lại menu chính.
   - Khác: in `Lỗi: Lựa chọn lọc phải từ 1 đến 4` rồi quay về menu chính.

## 3. Mốc tìm cho bisect; bảng vị trí trên dữ liệu mẫu

- **Mốc `bisect_left`**:
  - `in_range(catalog, low, high)`: `left = bisect_left(catalog, (low,))`, `right = bisect_left(catalog, (high + 1,))`, trả `catalog[left:right]`.
  - `below(catalog, price)`: `right = bisect_left(catalog, (price,))`, trả `catalog[:right]`.
  - `at_least(catalog, price)`: `left = bisect_left(catalog, (price,))`, trả `catalog[left:]`.
  - `suggest(catalog, budget)`: `idx = bisect_left(catalog, (budget + 1,))`, cận dưới là `catalog[idx - 1]` (nếu `idx > 0`), cận trên là `catalog[idx]` (nếu `idx < len(catalog)`).
- **Vì sao `(giá,)` đứng trước mọi sản phẩm cùng giá**: trong Python, so sánh tuple theo từng phần tử; tuple 1 phần tử `(gia,)` ngắn hơn `(gia, ma, ten)` nên luôn nhỏ hơn mọi sản phẩm có cùng `gia`.

| Mốc `gia` | `bisect_left(catalog, (gia,))` | Ý nghĩa trên `make_catalog()` (8 mục) |
| :---: | :---: | :--- |
| `3.990.000` | `1` | Đầu nhóm `3.990.000` (`NK1002`, `NK1005`) |
| `4.000.000` | `3` | Sau nhóm `3.990.000`, trước `NK1001` (`6.490.000`) |
| `8.990.000` | `4` | Đầu nhóm `8.990.000` (`NK1004`, `NK1008`) |
| `9.000.000` | `6` | Sau nhóm `8.990.000`, trước `NK1003` (`12.990.000`) |

## 4. Mốc "giá đến + 1"

- Dùng `(high + 1,)` với `bisect_left` đảm bảo lấy hết mọi sản phẩm có `gia <= high` (bao gồm cả biên trên).
- `bisect_right(catalog, (high,))` **sai** vì khi gặp các tuple có cùng `high`, phần tử 1-tuple `(high,)` luôn nhỏ hơn `(high, ma, ten)` nên `bisect_right` dừng ngay **trước** nhóm sản phẩm có giá bằng `high`, làm mất toàn bộ sản phẩm đúng bằng `high`.

## 5. Big-O

- `in_range`, `below`, `at_least`: `O(log n + k)` (`O(log n)` tìm mốc bằng `bisect_left`, `O(k)` tạo list lát cắt với `k` là số phần tử khớp).
- `suggest`: `O(log n)` (chỉ truy cập tối đa 2 phần tử, không lát cắt).
- `add_product`: `O(n)` trong trường hợp xấu nhất do `bisect.insort` dịch chuyển phần tử của `list` (kiểm tra trùng `codes` là `O(1)` trung bình).