"""Tra cứu mã sản phẩm trong kho trang sức PNJ: danh sách luôn xếp theo mã, tra và thêm bằng tìm kiếm nhị phân tự viết."""


def make_stock():
    """Có sẵn. Dữ liệu mẫu: list các cặp (mã sản phẩm, tên) đã xếp tăng dần theo mã."""
    return [("PNJ1003", "Nhẫn vàng 18K"), ("PNJ1008", "Dây chuyền bạc"), ("PNJ1012", "Bông tai kim cương"),
            ("PNJ1017", "Lắc tay vàng trắng"), ("PNJ1021", "Mặt dây ngọc trai"), ("PNJ1026", "Nhẫn cưới 14K"),
            ("PNJ1030", "Vòng tay bạc")]


def check_code(code):
    """Mã dạng PNJ và 4 chữ số (không phân biệt hoa thường); trả mã viết hoa."""
    error_message = "Mã sản phẩm phải có dạng PNJ và 4 chữ số"
    if not isinstance(code, str):
        raise ValueError(error_message)
    normalized_code = code.strip().upper()

    if len(normalized_code) != 7 or normalized_code[:3] != "PNJ":
        raise ValueError(error_message)

    for character in normalized_code[3:]:
        if character < "0" or character > "9":
            raise ValueError(error_message)

    return normalized_code


def find_item(items, code):
    """Tìm kiếm nhị phân theo mã trên items đã xếp; trả (vị trí hoặc None, số lần xét items[mid]).

    Tự viết trên đoạn đóng [lo, hi]; không dùng bisect, in, index(); không sửa items.
    """
    normalized_code = check_code(code)
    left = 0
    right = len(items) - 1
    checks = 0

    while left <= right:
        mid = (left + right) // 2
        checks += 1
        current_code = items[mid][0]

        if current_code == normalized_code:
            return mid, checks
        if current_code < normalized_code:
            left = mid + 1
        else:
            right = mid - 1
    return None, checks


def insert_position(items, code):
    """Vị trí đầu tiên i có items[i][0] >= code (len(items) nếu code lớn hơn mọi mã). Tự viết, không dùng bisect."""
    normalized_code = check_code(code)
    left = 0
    right = len(items)

    while left < right:
        mid = (left + right) // 2

        if items[mid][0] < normalized_code:
            left = mid + 1
        else:
            right = mid 
    return left


def add_item(items, code, name):
    """Thêm sản phẩm vào đúng chỗ để items vẫn xếp theo mã; trả (mã chuẩn hóa, vị trí đã chèn)."""
    normalized_code = check_code(code)

    existing_position, _ = find_item(items, normalized_code)
    if existing_position is not None:
        raise ValueError(f"Mã sản phẩm đã có: {normalized_code}")

    error_message = "Tên sản phẩm phải có từ 1 đến 30 ký tự"
    if not isinstance(name, str):
        raise ValueError(error_message)

    cleaned_name = name.strip()
    if not 1 <= len(cleaned_name) <= 30:
        raise ValueError(error_message)

    position = insert_position(items, normalized_code)
    items.insert(position, (normalized_code, cleaned_name))

    return normalized_code, position
