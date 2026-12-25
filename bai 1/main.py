"""CLI CGV. Các hàm nghiệp vụ nằm trong suat_chieu.py."""
from suat_chieu import make_shows, sort_shows, book_ticket, available_shows


def print_shows(shows):
    for index, (show_id, movie, time, room, seats) in enumerate(shows, 1):
        print(f"{index}. {show_id} | {time} | {room} | {movie} | {seats} ghế")


def main():
    shows = make_shows()
    while True:
        print("===== CGV - LỊCH SUẤT CHIẾU =====")
        print("1. Xem lịch theo tiêu chí\n2. Đặt vé\n3. Xem suất còn vé\n4. Thoát")
        choice = input("Chọn chức năng (1-4): ").strip()
        if choice == "1":
            print("1. Theo giờ chiếu\n2. Nhiều ghế trống nhất\n3. Theo tên phim")
            try:
                criterion = int(input("Chọn tiêu chí (1-3): ").strip())
                if criterion not in (1, 2, 3):
                    raise ValueError("Tiêu chí phải là 1, 2 hoặc 3")
                print_shows(sort_shows(shows, criterion))
            except (ValueError, TypeError) as error:
                message = str(error)
                if message != "Tiêu chí phải là 1, 2 hoặc 3":
                    message = "Tiêu chí phải là 1, 2 hoặc 3"
                print(f"Lỗi: {message}")
        elif choice == "2":
            show_id = input("Mã suất: ").strip()
            raw_quantity = input("Số vé: ").strip()
            try:
                quantity = int(raw_quantity)
            except ValueError:
                quantity = 0
            try:
                remaining = book_ticket(shows, show_id, quantity)
                actual_id = next(show[0] for show in shows if show[0].casefold() == show_id.casefold())
                print(f"Đã đặt vé suất {actual_id}, còn {remaining} ghế")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            print_shows(available_shows(shows))
        elif choice == "4":
            break
        else:
            print("Lỗi: Chức năng phải là 1, 2, 3 hoặc 4")
        print()


if __name__ == "__main__":
    main()
