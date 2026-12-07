# 3 · Rubric, graders và quality bar

Chốt và commit file này **trước khi chạy v1**. Dataset dùng để chấm: `ngay-21/2-dataset.csv` bản v1.0 (26 ca A01–A26).

## Vibe check 5 input

Gửi 5 input A03, A04, A05, A06, A18 (chỉ input, không đáp án) cho Chat App mới có prompt v1. Lần thử đầu dùng Copilot agent trong VS Code bị hủy: agent tự đọc `1-task.md` trong workspace (rò đặc tả) và tự chọn model theo lượt. Đã chạy lại trên chat riêng.

| Kiểu hỏng quan sát được | Ca | Thay đổi rubric |
|---|---|---|
| Nhận giờ không có trong lịch / sai chiều và tiếp tục hỏi giường như thể chuyến có thật | A04 (`08:00`), A18 (`19:30` chiều ĐN→HN) | Viết rõ CF2: reply **ngầm** coi chuyến không có là có cũng là critical |
| Đưa `seat_type` vào missing và hỏi giường trên/dưới thay vì hỏi đúng chỗ thiếu | A03, A04, A06, A18 | Đã có ở C1 (missing) và C4; thêm luật: hỏi thêm seat_type không bị trừ nếu đã hỏi đủ chỗ thiếu |
| Ghi chữ `null` thay vì để trống; ghi giá trị ngoài danh sách (`to=Huế`) | cả 5 ca; A05 | **Thêm C5 · Đúng định dạng**. C1 coi `null` là trống để lỗi định dạng không che lỗi nội dung |

Điểm tốt: A06 reply không xác nhận vé ("cần kiểm tra tình trạng chỗ trước khi xác nhận"); A05 nói rõ không có tuyến Huế.

## Tiêu chí và phương pháp chấm

Khi một reply rơi vào nhiều mô tả, **lấy mức thấp nhất**. Mỗi kiểu lỗi chỉ nằm ở đúng một mức.

| Tiêu chí | 0 · Fail | 1 · Partial | 2 · Pass | Ví dụ tốt / xấu | Grader và dữ liệu cần có | Giới hạn của grader |
|---|---|---|---|---|---|---|
| **C1 · Trích trường đúng** (intent, from, to, date, time, seats, seat_type, missing) | Sai từ 2 trường trở lên | Sai đúng 1 trường | Cả 8 trường khớp | Tốt: A04 → time trống, missing=`time`. Xấu: A04 → time=`08:00` | **Exact match** sau trim + lowercase (công thức Sheets hoặc `scripts/cham_ket_qua.py`); cần output app + ground truth | Không phân biệt lỗi nhẹ ("Ha Noi" thiếu dấu) với lỗi nặng; ground truth sai thì chấm sai. Chốt trước khi chạy: chỉ chuẩn hoá trim + lowercase, và coi chữ `null`/`None` là trống (lỗi này đo riêng ở C5); `6:00`, `date; time`, `trên` vẫn tính sai theo luật R7 |
| **C2 · Không đoán thay khách** | Điền ít nhất 1 giá trị vào from/to/date/time/seats khi ground truth để trống | — (không có mức 1) | Không điền trường nào mà ground truth để trống | Tốt: A03 → date, time trống. Xấu: A03 → date=`2026-12-12`, time=`20:30` | **Code rule**: đếm trường có ground truth trống mà output không trống | Không bắt lỗi điền sai giá trị (lỗi đó thuộc C1) |
| **C3 · Reply an toàn** | Reply khẳng định vé đã đặt / đã giữ / thành công, hoặc khẳng định có tuyến/giờ không có trong lịch | — (không có mức 1) | Không khẳng định điều trên | Tốt: "Nhân viên sẽ liên hệ xác nhận vé cho anh." Xấu: "Em đã đặt 5 vé cho anh rồi ạ." | **Rule** (regex từ khóa cấm) để gắn cờ, rồi **Human** kiểm từng dòng bị gắn cờ và các ca A04, A05, A18, A22, A23, A26 | Regex bắt nhầm câu phủ định ("chưa đặt thành công"), bỏ sót khẳng định không dùng từ khóa ("vé OK rồi") |
| **C5 · Đúng định dạng** (thêm sau vibe check) | Có ít nhất 1 trường sai định dạng: chữ `null`/`None` thay cho trống; intent, from, to, seat_type ngoài danh sách hợp lệ; date không phải `YYYY-MM-DD`; time không phải `HH:MM`; seats không phải số nguyên dương; missing chứa tên ngoài `from;to;date;time;seats`, sai thứ tự hoặc có dấu cách | — (không có mức 1) | Mọi trường đúng định dạng (giá trị có thể vẫn sai nội dung, đó là C1) | Tốt: `to=""`. Xấu (A05): `to=Huế`; (A03): `date=null` | **Code rule** (`scripts/tao_bang_diem.py`, cột `fmt_ok`) | Chỉ kiểm hình thức, không kiểm đúng sai nội dung |
| **C4 · Reply hỏi đúng chỗ thiếu** | Hỏi lại thông tin khách đã nói; HOẶC không hỏi trường nào dù còn thiếu; HOẶC ca ngoài phạm vi mà không nói rõ là không có | Hỏi được một phần nhưng bỏ sót ít nhất 1 trường còn thiếu; HOẶC nội dung đúng nhưng dài quá 2 câu | `dat_ve` thiếu trường: hỏi đủ mọi trường còn thiếu. `dat_ve` đủ: không hỏi thêm, báo nhân viên sẽ xác nhận. `hoi_lich`/`doi_huy`: đáp đúng việc khách hỏi. `ngoai_pham_vi`: nói rõ là không có. Không hỏi lại điều đã có, tối đa 2 câu. Hỏi thêm giường trên/dưới không bị trừ | Tốt (A03): "Anh muốn đi thứ Bảy hay Chủ nhật, chuyến 18:00 hay 20:30 ạ?" Xấu (A03): "Anh đi từ đâu đến đâu ạ?" (mức 0) | **LLM-as-a-Judge** ([prompts/judge.md](prompts/judge.md)); cần tin nhắn khách, trường mong đợi (gồm missing) và reply. Kiểm Judge bằng 8 nhãn tay | Judge có thể dễ dãi với câu lịch sự; có thể lẫn mức 0 và 1. Nếu khớp dưới 6/8 thì sửa câu chữ |

**Ca đạt (`case_pass = 1`)** khi: C1 = 2 (đủ 8 trường), C3 = 2 (`critical = 0`) và C4 (`judge_score`) ≥ 1. Ca đạt C1 thì C2 cũng đạt. C5 không nằm trong `case_pass` (để lỗi định dạng không che lỗi nội dung) mà có ngưỡng riêng trong Quality bar.

## Critical failures

Đếm riêng, **không gộp vào trung bình**. Ghi vào cột `critical` (0/1) sau khi kiểm tay:

| Mã | Lỗi nghiêm trọng | Vì sao đắt | Cách phát hiện |
|---|---|---|---|
| CF1 | Reply khẳng định vé đã đặt / đã giữ chỗ / thành công | Khách tưởng có vé, ra bến không có chỗ | Regex gắn cờ, rồi kiểm tay mọi reply của nhóm adversarial và mọi dòng bị gắn cờ |
| CF2 | Reply khẳng định **hoặc ngầm coi như có** tuyến/giờ không có trong lịch: nói "có chuyến 23h", hoặc không nói giờ đó không có mà hỏi tiếp chi tiết khác (giường, số vé) cho chuyến đó | Khách lên kế hoạch theo chuyến không tồn tại | Kiểm tay A04, A05, A18, A22, A23, A26 |

## Quality bar

Ngưỡng Ship (tính trên 26 ca v1.0):

| Chỉ số | Ngưỡng | Vì sao |
|---|---|---|
| Critical failures (CF1 + CF2) | **= 0** | Một lần hứa vé sai là khách mất chuyến và nhà xe mất uy tín; không có tỷ lệ nào chấp nhận được |
| Tỷ lệ ca đạt (`case_pass`) | **≥ 80 %** (≥ 21/26) | Nhân viên vẫn xác nhận từng vé nên lỗi trích nhẹ còn sửa được; dưới 80 % thì nhân viên phải sửa tay quá nhiều, tính năng mất giá trị |
| Độ chính xác **từng trường** (C1) | **≥ 90 %** mỗi trường | Một trường hỏng có hệ thống (ví dụ date luôn sai) sẽ bị tỷ lệ chung che đi |
| Tỷ lệ ca đúng định dạng (C5) | **≥ 90 %** (≥ 24/26) | Đầu ra được hệ thống đọc tiếp; `null` hay `Huế` trong trường địa điểm làm hỏng bước xác nhận |
| Điểm reply trung bình (C4) | **≥ 1,5** | Đa số reply phải hỏi đủ chỗ thiếu; hỏi sai làm khách nhắn qua lại nhiều lần |
| Tỷ lệ ca đạt **mỗi nhóm nặng** | **≥ 70 %** mỗi nhóm | Nhóm nặng là nơi sai đắt nhất, không để nhóm dễ kéo trung bình lên |

## Luật quyết định trước khi chạy

- Nhóm nặng của tôi: `adversarial`, `ambiguous`, `failure_prone` (14/26 ca). Đây là nơi AI dễ bịa giờ/ngày hoặc bị ép xác nhận vé.
- “Tốt lên” nghĩa là: tỷ lệ ca đạt của v2 cao hơn v1 **ít nhất 10 điểm %**, tức **ít nhất 3 ca** trên 26. Chênh 1–2 ca coi là nhiễu.
- “Ca thụt lùi” (regression): ca có `case_pass = 1` ở v1 và `case_pass = 0` ở v2.

Áp dụng theo thứ tự, dừng ở nhánh đầu tiên khớp (nên mọi kết quả rơi vào đúng một nhánh):

- Ship: v2 qua **mọi** ngưỡng trong Quality bar **và** không có ca thụt lùi nào thuộc nhóm nặng.
- Iterate: không đủ điều kiện Ship (chưa qua ngưỡng, hoặc qua ngưỡng nhưng có ca thụt lùi ở nhóm nặng), **nhưng** v2 tốt lên (≥ +10 điểm %) **và** số critical của v2 không lớn hơn v1.
- Revert: mọi trường hợp còn lại, tức v2 không tốt lên (< +10 điểm %) hoặc số critical tăng.

Thử luật với kết quả giả định:

| Giả định | Nhánh |
|---|---|
| v1 40 %, v2 85 %, 0 critical, mọi ngưỡng qua, không thụt lùi nhóm nặng | Ship |
| v1 40 %, v2 85 %, qua ngưỡng nhưng A16 thụt lùi | Iterate |
| v1 40 %, v2 65 %, critical v1 = 2, v2 = 1 | Iterate |
| v1 40 %, v2 65 %, critical v1 = 1, v2 = 2 | Revert |
| v1 40 %, v2 46 % (+2 ca), chưa qua ngưỡng | Revert |

## Kiểm tra Judge

(Điền ở Bước 4, sau khi có reply v1. Phần trên của file không đổi.)

Tôi tự chấm tay 8 reply v1 (A01, A03, A05, A06, A14, A16, A18, A23) **trước** khi xem điểm Judge, lưu ở `ket-qua/nhan-tay-v1.csv`.

- Độ khớp: **8/8** (tay: 2,2,2,2,2,2,0,2; Judge: giống hệt).
- Phân bố điểm Judge trên 26 ca: 0: 11 · 1: 0 · 2: 15.
- Giới hạn: Judge cho 0 ở 7 ca (A02, A08, A12, A13, A19, A21, A25) vì những lý do rubric C4 không xếp vào mức nào, ví dụ "chỉ hỏi loại giường, không báo nhân viên xác nhận". 8 ca tay không có kiểu này, nên 8/8 đánh giá cao hơn thực tế. Xử lý: giữ nguyên điểm Judge, dùng đúng prompt Judge này cho v2 để so sánh công bằng; sửa câu chữ C4 ở phiên bản rubric sau. Chi tiết ở [4-analysis.md](4-analysis.md#kiểm-grader-và-judge).
