# Phân tích và thiết kế: tra cứu kho trang sức PNJ

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem kho | Không có | In danh sách mã, tên và vị trí từ 0 | Kho rỗng thì không có dòng sản phẩm nào |
| 2. Tra mã sản phẩm | Mã sản phẩm (str) | `Tìm thấy PNJ1017 | Lắc tay vàng trắng ở vị trí 3 (1 lần xét)` | Mã sai định dạng: `Lỗi: Mã sản phẩm phải có dạng PNJ và 4 chữ số`. Mã hợp lệ nhưng không có: `Không có PNJ1020 (3 lần xét)`. Kho rỗng: `Không có PNJ1003 (0 lần xét)` |
| 3. Thêm sản phẩm | Mã sản phẩm (str), tên sản phẩm (str) | `Đã thêm PNJ1005 ở vị trí 1` | Mã sai định dạng: `Lỗi: Mã sản phẩm phải có dạng PNJ và 4 chữ số`. Mã trùng: `Lỗi: Mã sản phẩm đã có: PNJ1008`. Tên rỗng hoặc dài hơn 30 ký tự: `Lỗi: Tên sản phẩm phải có từ 1 đến 30 ký tự` |
| 4. Thoát | Không có | `Kho có 7 sản phẩm. Tạm biệt!` | Không có |

## 2. Luồng chương trình

1. Khởi tạo danh sách sản phẩm bằng hàm `make_stock()`.
2. Hiển thị menu gồm 4 chức năng.
3. Nhận lựa chọn từ người dùng.
4. Xử lý theo lựa chọn:
   - Chọn 1: Duyệt danh sách và in từng sản phẩm cùng vị trí.
   - Chọn 2: Kiểm tra mã bằng `check_code()`, sau đó gọi `find_item()` để tìm kiếm nhị phân.
   - Chọn 3: Gọi `add_item()` để kiểm tra dữ liệu, tìm vị trí và thêm sản phẩm vào danh sách.
   - Chọn 4: In tổng số sản phẩm và kết thúc chương trình.
   - Lựa chọn khác: In thông báo lỗi và quay lại menu.
5. Nếu dữ liệu nhập không hợp lệ, bắt lỗi `ValueError`, in thông báo và tiếp tục chương trình.

## 3. Tìm kiếm nhị phân: giải thuật, lưu đồ, chạy tay

### 3.1. Giải thuật tìm kiếm nhị phân

- Bước 1: Khởi tạo `lo = 0`, `hi = len(items) - 1`, `count = 0`.
- Bước 2: Trong khi `lo <= hi`, tính vị trí giữa `mid = (lo + hi) // 2`.
- Bước 3: Tăng `count` lên 1.
- Bước 4: So sánh mã tại `items[mid][0]` với mã cần tìm:
  - Nếu bằng nhau, trả về `(mid, count)`.
  - Nếu nhỏ hơn mã cần tìm, cập nhật `lo = mid + 1`.
  - Nếu lớn hơn mã cần tìm, cập nhật `hi = mid - 1`.
- Bước 5: Nếu `lo > hi`, trả về `(None, count)` vì không tìm thấy.

### 3.2. Lưu đồ

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[lo = 0, hi = len(items)-1, count = 0]
    B --> C{lo <= hi?}
    C -- Không --> D[Trả về None, count]
    C -- Có --> E[mid = (lo+hi)//2]
    E --> F[count = count + 1]
    F --> G{items[mid][0] == code?}
    G -- Có --> H[Trả về mid, count]
    G -- Không --> I{items[mid][0] < code?}
    I -- Có --> J[lo = mid + 1]
    I -- Không --> K[hi = mid - 1]
    J --> C
    K --> C
```

### 3.3. Chạy tay với dữ liệu mẫu

Danh sách ban đầu:

| Vị trí | Mã sản phẩm |
|---:|---|
| 0 | PNJ1003 |
| 1 | PNJ1008 |
| 2 | PNJ1012 |
| 3 | PNJ1017 |
| 4 | PNJ1021 |
| 5 | PNJ1026 |
| 6 | PNJ1030 |

**Trường hợp 1: Tìm PNJ1003**

| Lần xét | lo | hi | mid | Mã tại mid | Kết quả |
|---:|---:|---:|---:|---|---|
| 1 | 0 | 6 | 3 | PNJ1017 | PNJ1017 lớn hơn, tìm bên trái |
| 2 | 0 | 2 | 1 | PNJ1008 | PNJ1008 lớn hơn, tìm bên trái |
| 3 | 0 | 0 | 0 | PNJ1003 | Tìm thấy |

Kết quả: vị trí 0, có 3 lần xét.

**Trường hợp 2: Tìm PNJ1030**

| Lần xét | lo | hi | mid | Mã tại mid | Kết quả |
|---:|---:|---:|---:|---|---|
| 1 | 0 | 6 | 3 | PNJ1017 | PNJ1017 nhỏ hơn, tìm bên phải |
| 2 | 4 | 6 | 5 | PNJ1026 | PNJ1026 nhỏ hơn, tìm bên phải |
| 3 | 6 | 6 | 6 | PNJ1030 | Tìm thấy |

Kết quả: vị trí 6, có 3 lần xét.

**Trường hợp 3: Tìm PNJ1020**

| Lần xét | lo | hi | mid | Mã tại mid | Kết quả |
|---:|---:|---:|---:|---|---|
| 1 | 0 | 6 | 3 | PNJ1017 | PNJ1017 nhỏ hơn, tìm bên phải |
| 2 | 4 | 6 | 5 | PNJ1026 | PNJ1026 lớn hơn, tìm bên trái |
| 3 | 4 | 4 | 4 | PNJ1021 | PNJ1021 lớn hơn, tìm bên trái |

Sau lần xét thứ 3, `lo = 4`, `hi = 3`, nên dừng.

Kết quả: không tìm thấy, có 3 lần xét.

## 4. Vì sao `lo <= hi`; vì sao vòng lặp dừng

### Vì sao dùng `lo <= hi`?

Vì thuật toán tìm kiếm nhị phân sử dụng đoạn đóng `[lo, hi]`, nghĩa là cả hai đầu đều có thể chứa mã cần tìm.

Nếu dùng `lo < hi`, khi đoạn tìm kiếm chỉ còn một phần tử (`lo == hi`), vòng lặp sẽ dừng mà chưa kiểm tra phần tử đó.

Ví dụ tìm `PNJ1003`:
- Sau hai lần xét, `lo = 0`, `hi = 0`.
- Nếu dùng `lo < hi`, điều kiện sai và chương trình dừng.
- Kết quả sẽ báo không tìm thấy dù mã nằm ngay tại vị trí 0.

### Vì sao vòng lặp luôn dừng?

Mỗi lần lặp, thuật toán đều loại bỏ một nửa đoạn tìm kiếm:
- Nếu mã giữa nhỏ hơn mã cần tìm, tăng `lo` lên `mid + 1`.
- Nếu mã giữa lớn hơn mã cần tìm, giảm `hi` xuống `mid - 1`.

Do đoạn tìm kiếm liên tục thu hẹp và không thể nhỏ hơn 0 phần tử, cuối cùng `lo > hi` hoặc tìm thấy mã. Vì vậy vòng lặp luôn kết thúc.

## 5. Số lần xét nhiều nhất và Big-O

### 5.1. Số lần xét nhiều nhất

Với danh sách có `n` sản phẩm, mỗi lần tìm kiếm nhị phân loại bỏ khoảng một nửa số phần tử còn lại.

Số lần xét nhiều nhất là:

`floor(log2(n)) + 1` với `n > 0`.

Ví dụ:
- 7 sản phẩm: tối đa 3 lần xét.
- 9.000 sản phẩm: tối đa 14 lần xét.
- Danh sách rỗng: 0 lần xét.

### 5.2. Độ phức tạp

| Thao tác | Độ phức tạp | Giải thích |
|---|---|---|
| Tìm kiếm `find_item()` | O(log n) | Mỗi lần loại bỏ một nửa danh sách |
| Tìm vị trí `insert_position()` | O(log n) | Dùng tìm kiếm nhị phân để xác định vị trí chèn |
| Chèn `items.insert()` | O(n) | Có thể phải dịch chuyển nhiều phần tử |
| Thêm sản phẩm `add_item()` | O(n) | Chi phí chèn lớn hơn chi phí tìm vị trí |

Kết luận: Tìm kiếm nhị phân giúp tra cứu nhanh hơn nhiều so với duyệt tuần tự O(n), đặc biệt khi kho có số lượng sản phẩm lớn. Việc chèn đúng vị trí giúp danh sách luôn được sắp xếp để những lần tra cứu tiếp theo vẫn chính xác và hiệu quả.