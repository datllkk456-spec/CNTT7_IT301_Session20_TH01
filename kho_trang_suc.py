"""Tra cứu mã sản phẩm trong kho trang sức PNJ: danh sách luôn xếp theo mã, tra và thêm bằng tìm kiếm nhị phân tự viết."""


def make_stock():
    """Có sẵn. Dữ liệu mẫu: list các cặp (mã sản phẩm, tên) đã xếp tăng dần theo mã."""
    return [("PNJ1003", "Nhẫn vàng 18K"), ("PNJ1008", "Dây chuyền bạc"), ("PNJ1012", "Bông tai kim cương"),
            ("PNJ1017", "Lắc tay vàng trắng"), ("PNJ1021", "Mặt dây ngọc trai"), ("PNJ1026", "Nhẫn cưới 14K"),
            ("PNJ1030", "Vòng tay bạc")]


def check_code(code:str):
    """Mã dạng PNJ và 4 chữ số (không phân biệt hoa thường); trả mã viết hoa."""
    code = code.strip().upper()

    # Kiểm tra độ dài và 3 kí tự đầu, mã phải đúng 7 kí tự (3 chữ PNJ + 4 chữ số) và 4 kí tự cuối phải là chữ số
    if len(code) != 7 or not code.startswith("PNJ") or not code[3:].isdigit():
        raise ValueError("Mã sản phẩm phải có dạng PNJ và 4 chữ số")

    return code

def find_item(items, code):
    """Tìm kiếm nhị phân theo mã trên items đã xếp; trả (vị trí hoặc None, số lần xét items[mid]).

    Tự viết trên đoạn đóng [lo, hi]; không dùng bisect, in, index(); không sửa items.
    """
    length = len(items)
    lo = 0
    hi = length - 1
    count = 0

    while lo <= hi:
        mid = (lo + hi) // 2
        count += 1

        if items[mid][0] == code:
            return mid, count

        if items[mid][0] < code:
            lo = mid + 1
        else: 
            hi = mid - 1
    return None, count

def insert_position(items, code):
    """Vị trí đầu tiên i có items[i][0] >= code (len(items) nếu code lớn hơn mọi mã). Tự viết, không dùng bisect."""
    lo = 0
    hi = len(items)

    while lo < hi:
        mid = (lo + hi) // 2

        if items[mid][0] < code:
            lo = mid + 1
        else:
            hi = mid 
    return lo


def add_item(items, code, name):
    """Thêm sản phẩm vào đúng chỗ để items vẫn xếp theo mã; trả (mã chuẩn hóa, vị trí đã chèn)."""
    code = check_code(code)
    name = name.strip()

    if len(name) < 1 or len(name) > 30:
        raise ValueError("Tên sản phẩm phải có từ 1 đến 30 ký tự")

    pos = insert_position(items, code)

    if pos < len(items) and items[pos][0] == code:
        raise ValueError(f"Mã sản phẩm đã có: {code}")

    items.insert(pos, (code, name))

    return code, pos
