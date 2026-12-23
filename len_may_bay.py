"""Thứ tự lên máy bay của Vietjet Air: theo nhóm ưu tiên, rồi hàng ghế từ cuối máy bay lên."""

GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]


def make_passengers():
    """Có sẵn. Dữ liệu mẫu: list hành khách [mã vé, nhóm, ghế] theo thứ tự check-in."""
    return [["VJ1001", "Thường", "12C"], ["VJ1002", "SkyBoss", "2A"], ["VJ1003", "Thường", "31F"],
            ["VJ1004", "Hỗ trợ đặc biệt", "18B"], ["VJ1005", "Thường", "31A"], ["VJ1006", "SkyBoss", "1C"]]


def parse_seat(text):
    """Ghế dạng <hàng 1-40><chữ A-F>, ví dụ 31F; trả (hàng, chữ); sai thì ValueError."""
    cleaned = str(text).strip().upper()
    err_msg = "Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F"
    if len(cleaned) < 2 or len(cleaned) > 3:
        raise ValueError(err_msg)
    row_str, letter = cleaned[:-1], cleaned[-1]
    if not row_str.isdigit() or letter not in "ABCDEF":
        raise ValueError(err_msg)
    row = int(row_str)
    if row < 1 or row > 40:
        raise ValueError(err_msg)
    return row, letter


def group_rank(name):
    """Hạng của nhóm (0, 1, 2), không phân biệt hoa thường; sai thì ValueError."""
    cleaned = str(name).strip().lower()
    for idx, grp in enumerate(GROUPS):
        if grp.lower() == cleaned:
            return idx
    raise ValueError("Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường")


def check_in(passengers, ticket, group, seat):
    """Thêm hành khách; trả mã vé đã viết hoa."""
    norm_ticket = str(ticket).strip().upper()
    if len(norm_ticket) != 6 or norm_ticket[:2] != "VJ" or not norm_ticket[2:].isdigit():
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")

    if any(p[0].upper() == norm_ticket for p in passengers):
        raise ValueError(f"Hành khách đã check-in: {norm_ticket}")

    rank = group_rank(group)
    norm_group = GROUPS[rank]

    row, letter = parse_seat(seat)
    norm_seat = f"{row}{letter}"
    if any(p[2].upper() == norm_seat for p in passengers):
        raise ValueError(f"Ghế {norm_seat} đã có người")

    passengers.append([norm_ticket, norm_group, norm_seat])
    return norm_ticket


def _sort_key(passenger):
    """Khóa so sánh 3 tiêu chí: (hạng nhóm tăng, -số hàng để giảm dần, chữ ghế tăng)."""
    row, letter = parse_seat(passenger[2])
    return (group_rank(passenger[1]), -row, letter)


def boarding_order(passengers):
    """List MỚI theo thứ tự lên máy bay; Insertion sort, không sửa passengers."""
    result = [p[:] for p in passengers]
    for i in range(1, len(result)):
        current = result[i]
        current_key = _sort_key(current)
        j = i - 1
        while j >= 0 and _sort_key(result[j]) > current_key:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = current
    return result


def board(passengers, k_text):
    """Mời k khách đầu theo thứ tự lên máy bay (k từ 1 đến số khách đang chờ); xóa họ khỏi danh sách; trả list mã vé."""
    total = len(passengers)
    if total == 0:
        raise ValueError("Không còn khách chờ")

    k_str = str(k_text).strip()
    if not k_str.isdigit():
        raise ValueError(f"Số khách phải từ 1 đến {total}")
    k = int(k_str)
    if k < 1 or k > total:
        raise ValueError(f"Số khách phải từ 1 đến {total}")

    ordered = boarding_order(passengers)
    invited = [p[0] for p in ordered[:k]]
    invited_set = set(invited)

    # Xóa trực tiếp trên list passengers gốc
    remaining = [p for p in passengers if p[0] not in invited_set]
    passengers[:] = remaining
    return invited
