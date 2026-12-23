# Phân tích và thiết kế: thứ tự lên máy bay Vietjet

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| `parse_seat(text)` | `text` (`str`) | Tuple `(hàng, chữ)`, ví dụ `(31, "F")` | `ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")` khi sai định dạng, hàng `< 1` hoặc `> 40`, chữ ngoài `A-F` |
| `group_rank(name)` | `name` (`str`) | Số nguyên `0` (`Hỗ trợ đặc biệt`), `1` (`SkyBoss`), `2` (`Thường`) | `ValueError("Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường")` |
| `check_in(passengers, ticket, group, seat)` | `passengers` (`list`), `ticket`, `group`, `seat` (`str`) | Mã vé viết hoa (`str`), thêm `[mã, nhóm, ghế]` chuẩn vào `passengers` | `ValueError("Mã vé phải có dạng VJ và 4 chữ số")`, `ValueError("Hành khách đã check-in: <mã>")`, lỗi nhóm/ghế, `ValueError("Ghế <ghế> đã có người")` |
| `boarding_order(passengers)` | `passengers` (`list`) | List MỚI đã xếp theo 3 khóa bằng Insertion sort; không sửa `passengers` | Đảm bảo 3 khóa: nhóm tăng, hàng giảm, chữ ghế tăng; giữ nguyên danh sách gốc |
| `board(passengers, k_text)` | `passengers` (`list`), `k_text` (`str`) | List mã vé `k` khách đầu và xóa họ khỏi `passengers` | `ValueError("Không còn khách chờ")` nếu rỗng; `ValueError("Số khách phải từ 1 đến <n>")` nếu `k <= 0`, `k > n`, hoặc không phải số |
| `main()` | Lựa chọn menu `1`–`4`, dữ liệu nhập từ bàn phím | In thứ tự (`Không còn khách chờ` nếu rỗng), `Đã check-in <mã>`, `Mời lên máy bay: <mã>, ...`, `Còn <n> khách chờ. Tạm biệt!` | Menu sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.`; lỗi nghiệp vụ: `Lỗi: <thông báo>` |

## 2. Luồng chương trình

1. Khởi tạo `passengers = make_passengers()`.
2. Lặp vô hạn: gọi `show_menu()` và đọc `choice`.
3. Nếu `choice == "1"`:
   - Nếu `passengers` rỗng → in `Không còn khách chờ`.
   - Ngược lại → gọi `boarding_order(passengers)`, in từng dòng `<stt>. <mã vé> | <nhóm> | ghế <ghế>`.
4. Nếu `choice == "2"`: đọc mã vé, nhóm, ghế → gọi `check_in(...)` trong `try/except ValueError`; thành công in `Đã check-in <mã>`, lỗi in `Lỗi: <msg>`.
5. Nếu `choice == "3"`:
   - Nếu `passengers` rỗng → in `Không còn khách chờ`.
   - Ngược lại → đọc `k_text`, gọi `board(...)` trong `try/except ValueError`; thành công in `Mời lên máy bay: <mã>, <mã>`, lỗi in `Lỗi: <msg>`.
6. Nếu `choice == "4"`: in `Còn <n> khách chờ. Tạm biệt!` và thoát vòng lặp.
7. Khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.`.

## 3. Khóa so sánh ba tiêu chí

Với mỗi hành khách `p = [ticket, group, seat]`, ta tách `(row, letter) = parse_seat(seat)` và lấy `rank = group_rank(group)`. Khóa so sánh là tuple:

```python
(rank, -row, letter)
