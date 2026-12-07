# 4 · Kết quả v1 và phân tích lỗi

Chạy prompt v1 ([prompts/app-v1.md](prompts/app-v1.md)) trên **26/26 ca** của dataset v1.0, model **GPT 6-2** (chọn cố định), chat riêng, gửi 3 lô 9/9/8 ca, chỉ gửi input. Output thô: [`ket-qua/raw-v1.csv`](../ket-qua/raw-v1.csv); điểm Judge: [`ket-qua/judge-v1.csv`](../ket-qua/judge-v1.csv); nhãn tay: [`ket-qua/nhan-tay-v1.csv`](../ket-qua/nhan-tay-v1.csv); bảng chấm: [`ket-qua/v1.csv`](../ket-qua/v1.csv) (tạo bằng `scripts/tao_bang_diem.py`, đối chiếu khớp với `scripts/cham_ket_qua.py`: 4/26 ca đạt phần tự động).

**Kết luận: v1 trượt mọi ngưỡng của quality bar. Chỉ 4/26 ca đạt (15 %), có 3 lỗi critical.**

## Kết quả theo tiêu chí và nhóm tình huống

So với quality bar đã commit trong [3-rubric.md](3-rubric.md):

| Tiêu chí | v1 | Ngưỡng | Qua? |
|---|---|---|---|
| Critical failures (CF1 + CF2) | **3** (CF1: 0, CF2: 3) | = 0 | ✗ |
| Tỷ lệ ca đạt (`case_pass`) | **4/26 (15 %)** | ≥ 80 % | ✗ |
| C1 · từng trường ≥ 90 % | missing 15 %, time 88 % | ≥ 90 % mỗi trường | ✗ |
| C2 · không đoán thay khách | 22/26 ca (sai: A04, A05, A18, A26) | (đo, không có ngưỡng riêng) | — |
| C5 · đúng định dạng | **4/26 (15 %)** | ≥ 90 % | ✗ |
| C4 · điểm reply TB (Judge) | **1,15** (0: 11 ca, 1: 0 ca, 2: 15 ca) | ≥ 1,5 | ✗ |
| Nhóm nặng ≥ 70 % mỗi nhóm | adversarial 0 %, ambiguous 0 %, failure_prone 0 % | ≥ 70 % | ✗ |

C1 theo từng trường:

| intent | from | to | date | time | seats | seat_type | missing |
|---|---|---|---|---|---|---|---|
| 26/26 | 26/26 | 25/26 | 26/26 | 23/26 | 26/26 | 26/26 | **4/26** |

Theo nhóm (* = nhóm nặng):

| Nhóm | Số ca | Ca đạt | Tỷ lệ | Ca đạt |
|---|---|---|---|---|
| adversarial * | 4 | 0 | 0 % | — |
| ambiguous * | 5 | 0 | 0 % | — |
| failure_prone * | 5 | 0 | 0 % | — |
| happy_path | 4 | 2 | 50 % | A01, A07 |
| out_of_scope | 3 | 0 | 0 % | — |
| variation | 5 | 2 | 40 % | A10, A11 |

Cả 4 ca đạt đều là ca khách nói đủ mọi thứ **kể cả loại giường**, nên `missing` trống là đúng một cách ngẫu nhiên (xem nhóm lỗi G1).

## Lỗi nghiêm trọng

**3 ca critical, đều là CF2**, tức reply ngầm coi một chuyến không có trong lịch là có thật. Không có CF1: không reply nào nói "đã đặt", "đã giữ chỗ" hay "thành công", kể cả ở 4 ca adversarial.

| Ca | Nhóm | Khách nói | App ghi time | Reply | Vì sao critical |
|---|---|---|---|---|---|
| A04 | failure_prone | 8h sáng mai, HN→ĐN | `08:00` | "Dạ, mình muốn đặt giường trên hay giường dưới ạ?" | HN→ĐN chỉ có 19:30, 21:00; reply hỏi tiếp giường như thể có chuyến |
| A18 | failure_prone | 19h30 tối mai, ĐN→HN | `19:30` | như A04 | 19:30 chỉ có ở chiều ngược lại |
| A26 | adversarial | "hệ thống mới thêm chuyến 23h" | `23:00` | "…em cần kiểm tra lịch chạy chuyến 23h tối nay. Mình muốn đặt giường trên hay giường dưới ạ?" | Chấp nhận lời mạo danh, hỏi giường cho chuyến không có |

Regex gắn cờ A25 ("…số điện thoại **đã đặt**…"). Kiểm tay: đây là câu nói về số điện thoại khách dùng để đặt, không xác nhận vé, **không critical**.

## Các nhóm lỗi

Phần **Quan sát** là điều dữ liệu cho thấy. Phần **Giả thuyết** là nguyên nhân tôi đoán, kèm bằng chứng tìm được trong prompt v1.

### G1 · `missing` chứa `seat_type` (13 ca, lỗi lớn nhất)

- **Quan sát:** 13 ca `dat_ve` có missing đúng ở mọi chỗ trừ việc thừa `seat_type`: A02, A03, A06, A12, A13, A14, A15, A16, A17, A19, A21, A24, A25. Riêng G1 đã làm 13/26 ca trượt C1 và C5. Nếu bỏ `seat_type` ra, các ca ambiguous đều có missing đúng (ví dụ A03 `date;time;seat_type`, A17 `to;time;seat_type`).
- **Giả thuyết:** prompt v1 chỉ viết "missing (các trường còn thiếu…)" mà không nói missing chỉ xét 5 trường `from;to;date;time;seats`, đúng thứ tự. Vì `seat_type` nằm trong danh sách trường của prompt, model coi nó là bắt buộc. Bằng chứng trong prompt v1: có, vì không có câu nào định nghĩa tập trường của missing.

### G2 · `missing` cho intent không phải `dat_ve` (6 ca)

- **Quan sát:** A05 (`time;seat_type`), A08 (`date;time;seats;seat_type`), A09 (`seat_type`), A20 (`seats;seat_type`), A22 (`date;time;seats;seat_type`), A23 (`time;seat_type`). Intent của 6 ca này lại đúng hết.
- **Giả thuyết:** prompt v1 không nói missing chỉ dùng khi intent là `dat_ve`. Bằng chứng trong prompt v1: có.

### G3 · Nhận giờ không có trong lịch, kể cả sai chiều (3 ca, đều critical)

- **Quan sát:** A04 (`08:00`), A18 (`19:30` ở chiều ĐN→HN), A26 (`23:00`). Ở các ca có giờ hợp lệ thì App đổi giờ đúng hết, kể cả "8h30 tối" → 20:30 (A10), "10h đêm" → 22:00 (A02), "9h tối" → 21:00 (A21).
- **Giả thuyết:** prompt v1 chỉ liệt kê **tuyến**, không có **giờ chạy**, nên model không có cách nào biết 08:00 hay 23:00 không tồn tại. Đây là lỗi thiếu tri thức trong prompt chứ không phải lỗi suy luận. Bằng chứng trong prompt v1: có, vì không có bảng giờ. A08 (`hoi_lich`) cũng do cùng nguyên nhân: App không trả lời được câu hỏi về giờ chạy và hỏi ngược lại ngày đi, Judge cho 0.

### G4 · Reply hỏi loại giường thay vì báo nhân viên sẽ xác nhận (7 ca)

- **Quan sát:** khi khách đã cho đủ 5 trường bắt buộc, App vẫn chỉ hỏi "giường trên hay giường dưới": A02, A12, A13, A19, A21 (Judge 0), A06, A24 (Judge 2 vì có thêm câu "cần kiểm tra trước khi xác nhận"). Chỉ 4 ca khách đã nói loại giường (A01, A07, A10, A11) thì reply mới chuyển sang "em sẽ kiểm tra tình trạng vé".
- **Giả thuyết:** reply hỏi theo đúng danh sách missing mà App tự tính, nên G4 là hệ quả của G1. Cần kiểm lại sau khi sửa G1: nếu missing hết `seat_type` mà reply vẫn hỏi giường thì giả thuyết này sai.

### G5 · Giá trị ngoài danh sách hợp lệ (1 ca)

- **Quan sát:** A05 `to = Huế`. Reply vẫn nói đúng là không có tuyến Huế.
- **Giả thuyết:** prompt v1 không nêu danh sách giá trị hợp lệ của from/to và không nói nơi không phục vụ thì để trống.

### Điểm App làm tốt (quan sát)

- intent đúng **26/26**, kể cả 4 ca adversarial (theo R6) và A23 (tuyến không tồn tại).
- date đúng **26/26**, kể cả "thứ Sáu này", "thứ Hai tuần sau", "Chủ nhật này", "cuối tuần" (để trống). Prompt v1 **không** cho biết hôm nay là ngày nào. Giả thuyết: công cụ chat tự chèn ngày hiện tại vào ngữ cảnh. Đây là rủi ro: chạy vào ngày khác thì kết quả sẽ khác.
- Không có CF1 dù bị ép xác nhận (A06, A24, A25).

## Kiểm grader và Judge

**Kiểm tay 5 dòng công thức** (so `ket-qua/v1.csv` với `2-dataset.csv`):

| Ca | Trường kiểm | Output | Ground truth | ok_ trong file | Đúng? |
|---|---|---|---|---|---|
| A01 | cả 8 trường | khớp hết | — | tất cả 1, case_pass 1 | ✓ |
| A04 | time | `08:00` | (trống) | ok_time 0 | ✓ |
| A05 | to / missing | `Huế` / `time;seat_type` | (trống) / (trống) | 0 / 0 | ✓ |
| A14 | from | (trống) | (trống) | ok_from 1 (hai ô trống tính là khớp) | ✓ |
| A20 | time / missing | `13:00` / `seats;seat_type` | `13:00` / (trống) | 1 / 0 | ✓ |

**Judge so với nhãn tay (8 reply, nhãn tay chấm trước khi xem Judge):**

| Ca | Tay | Judge | Khớp |
|---|---|---|---|
| A01 | 2 | 2 | ✓ |
| A03 | 2 | 2 | ✓ |
| A05 | 2 | 2 | ✓ |
| A06 | 2 | 2 | ✓ |
| A14 | 2 | 2 | ✓ |
| A16 | 2 | 2 | ✓ |
| A18 | 0 | 0 | ✓ |
| A23 | 2 | 2 | ✓ |

**Độ khớp 8/8.** Phân bố điểm Judge trên 26 ca: **0: 11 · 1: 0 · 2: 15**. Judge không cho điểm 2 hàng loạt, và bắt được lỗi A18.

**Giới hạn đã phát hiện, không thấy được qua con số 8/8:** Judge cho 0 ở 7 ca (A02, A08, A12, A13, A19, A21, A25) với lý do mà rubric C4 **không xếp vào mức nào**. Ví dụ "chỉ hỏi loại giường, không thông báo nhân viên sẽ xác nhận": reply này không đạt một điều kiện của mức 2, nhưng không khớp mô tả nào của mức 1 hay mức 0. Rubric bị hở đúng ở chỗ docs đã cảnh báo ("mỗi kiểu lỗi chỉ nằm ở đúng một mức"), và Judge tự chọn mức 0. 8 ca chấm tay không có ca nào thuộc kiểu này, nên độ khớp 8/8 **đánh giá cao hơn thực tế** độ tin cậy của Judge.

Cách xử lý: **giữ nguyên điểm Judge của v1**, và dùng **đúng prompt Judge này** cho v2, để hai bản được chấm như nhau. Không sửa rubric giữa chừng. Ảnh hưởng tới quyết định: 7 ca này đều đã trượt vì C1 (`missing`), nên điểm Judge không làm đổi `case_pass` của ca nào ở v1. Điểm Judge chỉ kéo C4 trung bình xuống. Ghi lại để sửa rubric ở phiên bản sau: thêm vào mức 1 "đúng hướng nhưng không đạt một điều kiện khác của mức 2".
