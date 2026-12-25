# Phân tích và thiết kế — CGV Showtimes CLI

## Dữ liệu và luồng

Mỗi suất là `[mã, phim, giờ, phòng, ghế_trống]`. `make_shows()` trả lịch mẫu; đặt vé cập nhật đúng ghế của suất tìm được không phân biệt hoa thường. Menu nhận lựa chọn dạng chuỗi, chuyển dữ liệu cần thiết rồi gọi nghiệp vụ. Lỗi nghiệp vụ được bắt và in sau `Lỗi:`; vòng lặp tiếp tục.

| Chức năng | Input | Output / trường hợp lỗi |
|---|---|---|
| 1. Xem lịch | Tiêu chí 1–3 | Danh sách bản sao đã xếp. Tiêu chí khác in `Lỗi: Tiêu chí phải là 1, 2 hoặc 3`; lịch gốc không đổi. |
| 2. Đặt vé | Mã suất, số vé nguyên | Giảm ghế và in `Đã đặt vé suất <mã>, còn <n> ghế`. Mã lạ, hết vé, số vé ngoài khoảng được báo đúng thông điệp đề. |
| 3. Còn vé | Không có | Lọc ghế > 0 rồi xếp giờ/phòng; suất về 0 tự biến mất. |
| 4. Thoát | Không có | Kết thúc vòng lặp. |

Luồng: tạo lịch → lặp menu → xử lý chức năng → bắt lỗi nhập/nghiệp vụ → in kết quả → quay lại menu.

## Khóa sắp xếp

Python so sánh tuple từ trái qua phải; tại phần tử đầu tiên khác nhau, tuple có giá trị nhỏ hơn đứng trước.

- Tiêu chí 1: `(giờ, phòng)` tăng dần.
- Tiêu chí 2: `(-ghế_trống, giờ, phòng)` tăng dần. Dấu âm đưa số ghế lớn lên trước mà các tiêu chí phụ vẫn tăng dần.
- Tiêu chí 3: `(phim.casefold(), giờ)` tăng dần; `casefold` so tên không phân biệt hoa thường.

Chạy tay tiêu chí 2:

| Suất | Khóa |
|---|---|
| S01 | `(-42, 19:30, P3)` |
| S02 | `(-120, 09:15, P1)` |
| S03 | `(-42, 09:15, P2)` |
| S04 | `(0, 21:50, P1)` |
| S05 | `(-80, 14:00, P2)` |
| S06 | `(-42, 19:30, P1)` |

Thứ tự: **S02, S05, S03, S06, S01, S04**. Với `(ghế_trống, giờ, phòng)` và `reverse=True`, nhóm 42 ghế thành S01 (19:30 P3), S06 (19:30 P1), S03 (09:15 P2): giờ/phòng đều bị đảo, sai yêu cầu.

`sort_shows` gọi `sorted` một lần, thời gian `O(n log n)`, thêm bộ nhớ `O(n)`. `sorted(iterable)` tạo và trả list mới; `list.sort()` sắp trực tiếp list hiện tại và trả `None`.

## Bẫy và cách xử lý

- Suất trùng giờ: phòng tăng dần làm thứ tự xác định.
- Các suất 42 ghế: giờ tăng rồi phòng tăng.
- Xem theo khóa nào cũng không sửa lịch gốc vì `sorted` nhận list và trả bản mới.
- Suất 0 ghế báo hết; số vé phải từ 1 đến số ghế hiện tại; sau khi hết ghế, chức năng 3 loại suất đó.
- 20.000 suất dùng đúng một lần `sorted` cho mỗi lần gọi tiêu chí, đáp ứng độ phức tạp `O(n log n)`.
