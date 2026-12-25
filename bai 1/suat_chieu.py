"""Nghiệp vụ quản lý lịch suất chiếu CGV."""


def make_shows():
    """Tạo lịch mẫu: [mã, phim, giờ, phòng, số ghế trống]."""
    return [
        ["S01", "Lật Mặt 8", "19:30", "P3", 42],
        ["S02", "Doraemon", "09:15", "P1", 120],
        ["S03", "Lật Mặt 8", "09:15", "P2", 42],
        ["S04", "Mai", "21:50", "P1", 0],
        ["S05", "Doraemon", "14:00", "P2", 80],
        ["S06", "Mai", "19:30", "P1", 42],
    ]


def sort_shows(shows, criterion):
    """Trả lịch mới đã xếp theo tiêu chí 1, 2 hoặc 3; không sửa lịch gốc."""
    if criterion == 1:
        key = lambda show: (show[2], show[3])
    elif criterion == 2:
        key = lambda show: (-show[4], show[2], show[3])
    elif criterion == 3:
        key = lambda show: (show[1].casefold(), show[2])
    else:
        raise ValueError("Tiêu chí phải là 1, 2 hoặc 3")
    return sorted(shows, key=key)


def book_ticket(shows, show_id, quantity):
    """Đặt vé, trả về số ghế còn; lỗi nghiệp vụ được báo bằng ValueError."""
    show = next((item for item in shows if item[0].casefold() == show_id.casefold()), None)
    if show is None:
        raise ValueError(f"Không có suất {show_id}")
    if show[4] == 0:
        raise ValueError(f"Suất {show[0]} đã hết vé")
    if not isinstance(quantity, int) or quantity < 1 or quantity > show[4]:
        raise ValueError(f"Số vé phải từ 1 đến {show[4]}")
    show[4] -= quantity
    return show[4]


def available_shows(shows):
    """Lọc suất còn ghế và xếp theo giờ, phòng."""
    return sort_shows([show for show in shows if show[4] > 0], 1)
