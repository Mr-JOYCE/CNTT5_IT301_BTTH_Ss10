# Nhật ký giữ – sửa – loại bỏ (Phần C, Mức AI: AI-2)

Họ tên: ...............................  Mã sinh viên: ...............

Quyết định: **giữ** (đúng ở mọi trường hợp, giữ nguyên), **sửa** (giữ cách làm của AI, thêm hoặc thay vài dòng), **loại bỏ** (bỏ cách làm của AI, viết lại).
Bằng chứng: tên test `test_em_` em viết hoặc số đo thời gian em tự đo, kết quả với bản của AI và với bản em đã sửa.

| Hàm | Trường hợp em thử | Test hoặc số đo | Kết quả với bản AI | Quyết định | Dòng gây lỗi và cách sửa | Kết quả sau khi sửa |
|---|---|---|---|---|---|---|
| `note` | Nhật ký đã đầy (`log_size=3`) và kiểm tra thứ tự `list(room.log)` từ cũ đến mới | `test_em_note_order_and_full_log` | **FAILED** (`AssertionError`: ra `['SU_CO HV2001', 'DEN HV2001', 'DEN HV2002']`, làm mất dòng mới `VAO HV2001` bên phải) | **Sửa** | Dòng `room.log.appendleft(text)` chèn trái ngược quy ước cũ trái – mới phải. Sửa thành `room.log.append(text)`. | **PASSED** (`['DEN HV2002', 'VAO HV2001', 'SU_CO HV2001']`) |
| `peek_next` | Hàng chờ rỗng (`room.waiting` có 0 thí sinh) | `test_em_peek_next_empty` | **FAILED** (`IndexError: deque index out of range`) | **Sửa** | Dòng `return room.waiting[0]` không kiểm tra rỗng trước khi truy cập chỉ số `0`. Thêm `if not room.waiting: return None`. | **PASSED** (trả về `None`, giữ `len(room.waiting) == 0`) |
| `move_all_to_backup` | Hàng chờ rỗng (`test_em_move_all_to_backup_empty`) và hàng chờ dài `n = 25 000, 50 000, 100 000` | `test_em_move_all_to_backup_empty` và `do_thoi_gian.py` | Test rỗng PASSED, nhưng hiệu năng O(n²): 100 000 người mất **2874.78 ms** | **Loại bỏ** | Chuyển sang `list(room.waiting)` rồi `while queue: moved.append(queue.pop(0))` tốn O(n²) do mỗi `pop(0)` dịch phần còn lại. Viết lại O(n) bằng `while room.waiting: moved.append(room.waiting.popleft())`. | **PASSED**; 100 000 người còn **15.66 ms** |
| `waiting_position` | Hàng chờ có 1, nhiều người, không có mặt và hàng chờ rỗng | `test_waiting_position`, `test_em_waiting_position_empty` | **PASSED** (đúng cả khi hàng rỗng lẫn không tìm thấy) | **Giữ** | Không có lỗi: duyệt một lượt `room.waiting` (O(n)) từ đầu hàng, đếm từ 1, không thấy trả `None`. | **PASSED** |

Bảng số đo `move_all_to_backup` (chép từ máy em; đo bằng `timeit` trong `do_thoi_gian.py`, lấy giá trị nhỏ nhất qua 3 lần chạy cho mỗi mức `n`):

| n | Bản AI (ms) | Tỉ lệ | Bản đã sửa (ms) | Tỉ lệ |
|---|---|---|---|---|
| 25 000 | 167.06 | - | 2.72 | - |
| 50 000 | 757.05 | x4.53 | 5.68 | x2.09 |
| 100 000 | 2874.78 | x3.80 | 15.66 | x2.76 |

Kết quả cuối cùng của `python -m pytest -q test_ai_phong_thi.py`: `8 passed` (và toàn bộ `python -m pytest -q`: `16 passed`).

Vì sao 4 test AI viết sẵn đều xanh mà module vẫn sai? Trả lời trong 1-2 câu:

4 test AI viết sẵn chỉ kiểm tra các dữ liệu nhỏ, hợp lệ (không thử hàng chờ rỗng, không làm đầy `log` giới hạn và không đo thời gian với `n` lớn); riêng `test_note_writes_line` chỉ kiểm tra chuỗi có mặt bằng `in` thay vì kiểm tra thứ tự `list(room.log)`, nên che lấp lỗi `appendleft` của `note`, lỗi `IndexError` của `peek_next` và độ phức tạp O(n²) của `move_all_to_backup`.

Nếu em dùng AI trong phần này, ghi lại câu lệnh đã gửi và chỗ em không đồng ý với câu trả lời:

- Câu lệnh: Kiểm tra lại 4 hàm trong `ai_phong_thi.py` theo quy ước lớp `ExamRoom` ở `phong_thi.py`, viết test biên `test_em_*` và đo thời gian `move_all_to_backup` với `n = 25 000, 50 000, 100 000`.
- Chỗ không đồng ý và bằng chứng: Không đồng ý với lời giải thích của trợ lý AI ở đầu `ai_phong_thi.py` cho rằng "dùng `appendleft` để dòng mới nhất ở vị trí 0 cho tiện", vì `ExamRoom.log` quy ước dòng cũ ở trái – dòng mới ở phải nên `appendleft` làm `deque(maxlen=...)` đẩy nhầm dòng mới nhất ở bên phải ra ngoài (`test_em_note_order_and_full_log` chứng minh bị mất `"VAO HV2001"`). Ngoài ra AI khẳng định module đạt chất lượng qua 4 test xanh nhưng bỏ sót `IndexError` khi hàng rỗng ở `peek_next` (`test_em_peek_next_empty`) và dùng `list.pop(0)` gây O(n²) ở `move_all_to_backup` (100 000 phần tử mất `2874.78 ms` so với `15.66 ms` sau khi dùng `deque.popleft()`).
