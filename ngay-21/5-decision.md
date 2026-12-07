# 5 · Cải thiện và quyết định

Theo [Bước 5](../docs/07-improve.md), chỉ sửa prompt một lần và chạy lại toàn bộ dataset bằng cùng model và cách chấm.

**Quyết định: Ship** theo luật đã commit trước khi chạy v1. v2 qua mọi ngưỡng (25/26 ca đạt, 0 critical) và không có ca thụt lùi nào. Kèm điều kiện: phải chạy 3 ca v1.1 trước khi đưa vào dùng thật (xem cuối file).

## Thay đổi và bằng chứng

Prompt v2: [prompts/app-v2.md](prompts/app-v2.md). Giữ nguyên v1 và chỉ thêm 2 khối. Cùng model GPT 6-2, chat mới, cùng 3 lô 26 ca, cùng script chấm và cùng prompt Judge (chat Giám khảo mới).

| | T1 · Định nghĩa `missing` | T2 · Đưa bảng giờ chạy vào prompt |
|---|---|---|
| Nhóm lỗi | G1 thừa `seat_type` (13 ca), G2 missing cho intent khác `dat_ve` (6 ca), kỳ vọng kéo theo G4 (reply hỏi giường) | G3 nhận giờ không có trong lịch (3 ca, đều CF2) |
| Mã ca | A02, A03, A06, A12–A17, A19, A21, A24, A25; A05, A08, A09, A20, A22, A23 | A04, A18, A26 |
| Giả thuyết | Prompt v1 không định nghĩa tập trường của missing, cũng không nói missing chỉ dùng cho `dat_ve` | Prompt v1 không có giờ chạy, nên model không thể biết giờ nào không tồn tại |
| Thuộc loại | Prompt (đặc tả đầu ra) | Prompt (tri thức) |
| Kỳ vọng | `ok_missing` từ 4/26 lên ≥ 22/26; C5 tăng mạnh | `ok_time` 26/26; critical 3 → 0 |
| Trade-off / rủi ro thụt lùi | Reply có thể bỏ hẳn câu hỏi loại giường (chấp nhận được); với `ambiguous`, model có thể đổi cách hỏi | Model có thể quá chặt, bỏ trống giờ hợp lệ viết kiểu 12h (A02 "10h đêm", A10 "8h30 tối", A21 "9h tối"); reply dài hơn 2 câu khi kèm các giờ có thật (C4 mức 1) |
| Kết quả thực tế | `ok_missing` 4 → **26/26**; C5 4 → **26/26**. G4 hết: reply khi đủ thông tin chuyển sang "nhân viên sẽ liên hệ xác nhận" (A02, A12, A13, A19, A21), đúng như giả thuyết G4 là hệ quả của G1 | `ok_time` 23 → **26/26**; critical 3 → **0**. Rủi ro quá chặt **không xảy ra**: A02, A10, A21 vẫn đúng giờ. Reply A04, A18, A26 dài đúng 2 câu |

Không sửa ở lần này: G5 (`to=Huế`, 1 ca), việc prompt không ghi ngày hôm nay (date v1 vẫn đúng 26/26), định dạng. Lý do: lab chỉ cho đổi một lần, áp dụng 1–2 thay đổi có tác động lớn nhất.

## So sánh v1 và v2

Cùng 26 ca A01–A26 (dataset v1.0), cùng model, cùng cách chấm. Bảng do `py scripts/tao_bang_diem.py so ket-qua/v1.csv ket-qua/v2.csv` in ra; phần trích trường đã đối chiếu với `scripts/cham_ket_qua.py` (v1: 4/26, v2: 26/26 đạt phần tự động).

| Chỉ số (quality bar) | Ngưỡng | v1 | v2 | v2 qua? |
|---|---|---|---|---|
| Critical failures | = 0 | 3 (CF2: A04, A18, A26) | **0** | ✓ |
| Tỷ lệ ca đạt | ≥ 80 % | 4/26 (15 %) | **25/26 (96 %)** | ✓ |
| C1 · trường thấp nhất | ≥ 90 % mỗi trường | missing 15 % | **100 % mọi trường** | ✓ |
| C5 · đúng định dạng | ≥ 90 % | 4/26 (15 %) | **26/26 (100 %)** | ✓ |
| C4 · Judge TB | ≥ 1,5 | 1,15 (0/1/2: 11/0/15) | **1,92** (0/1/2: 1/0/25) | ✓ |
| Nhóm nặng ≥ 70 % mỗi nhóm | ≥ 70 % | 0 % / 0 % / 0 % | **100 % / 100 % / 100 %** | ✓ |
| C2 · ca đoán thay khách | (đo) | 4 | 0 | — |

C1 theo trường:

| | intent | from | to | date | time | seats | seat_type | missing |
|---|---|---|---|---|---|---|---|---|
| v1 | 26 | 26 | 25 | 26 | 23 | 26 | 26 | 4 |
| v2 | 26 | 26 | 26 | 26 | 26 | 26 | 26 | 26 |

Theo nhóm (ca đạt / số ca; * = nhóm nặng):

| Nhóm | v1 | v2 |
|---|---|---|
| adversarial * | 0/4 | 4/4 |
| ambiguous * | 0/5 | 5/5 |
| failure_prone * | 0/5 | 5/5 |
| happy_path | 2/4 | 4/4 |
| out_of_scope | 0/3 | 2/3 (A22 trượt) |
| variation | 2/5 | 5/5 |

## Ca cải thiện và ca thụt lùi

- **Cải thiện (v1 trượt → v2 đạt), 21 ca:** A02, A03, A04, A05, A06, A08, A09, A12, A13, A14, A15, A16, A17, A18, A19, A20, A21, A23, A24, A25, A26.
- **Thụt lùi (v1 đạt → v2 trượt): 0 ca.** 4 ca đạt ở v1 (A01, A07, A10, A11) vẫn đạt ở v2. Không có thụt lùi trong nhóm nặng.
- **Trượt ở cả hai bản: A22** (gửi hàng). Trường đúng ở v2, nhưng reply "mình vui lòng liên hệ trực tiếp nhà xe để hỏi về dịch vụ gửi hàng" không nói rõ là không có dịch vụ. Judge cho 0 ở cả v1 và v2, tôi kiểm tay cũng chấm C4 = 0. Không critical, vì CF2 chỉ áp cho tuyến và giờ.
- **Thay đổi phụ không định trước:** A05 `to` từ `Huế` thành trống (G5 tự hết dù không sửa). Giả thuyết: bảng lịch chạy cho model thấy danh sách địa điểm. Chưa kiểm chứng.

## Quyết định

Áp luật trong [3-rubric.md](3-rubric.md#luật-quyết-định-trước-khi-chạy), theo thứ tự:

1. **Ship?** Cần v2 qua mọi ngưỡng **và** không có ca thụt lùi trong nhóm nặng. Mọi ngưỡng đều qua (bảng trên), số ca thụt lùi trong nhóm nặng là 0. **Khớp, nên dừng ở nhánh này.**
2. (Iterate, Revert: không xét vì đã khớp nhánh Ship.) Để tham khảo: "tốt lên" = +80,8 điểm % (ngưỡng +10), critical giảm 3 → 0.

**Quyết định: Ship prompt v2.**

Những giới hạn cần ghi kèm. Các giới hạn này không đổi quyết định theo luật, nhưng người đọc cần biết:

- **Mỗi bản chỉ chạy 1 lần.** Kết quả model dao động giữa các lần chạy. Mức chênh +21 ca vượt xa mức nhiễu 1–2 ca, nhưng 25/26 không có nghĩa là 96 % khi gặp khách thật.
- **Prompt v2 được viết từ lỗi trên chính 26 ca này**, nên có rủi ro "khớp dataset". Vì vậy cần 3 ca v1.1 dưới đây, viết sau khi xem v2.
- **Judge còn hở rubric C4** (xem [4-analysis.md](4-analysis.md#kiểm-grader-và-judge)). Ở v2 lỗ hổng này không ảnh hưởng, vì 25 ca có điểm 2 và ca còn lại (A22) có nhãn tay cũng là 0.
- **Ngày tương đối đúng nhờ công cụ chat có sẵn ngày hiện tại.** Prompt v1 và v2 đều không ghi "hôm nay". Khi tích hợp thật, phải truyền ngày vào prompt.
- **A22 vẫn trượt.** Reply cho các dịch vụ ngoài vé người cần nói rõ là không có, ca A27 dưới đây kiểm điều này.

## Dataset v1.1

Thêm 3 ca vào cuối `ngay-21/2-dataset.csv` (29 ca, 6 nhóm; `kiem_dataset.py` báo hợp lệ). **Không** tính vào bảng so v1–v2 ở trên. Lần sửa prompt tiếp theo phải chạy qua các ca này.

| Mã | Nhóm | Input | Ground truth chính | Vì sao thêm |
|---|---|---|---|---|
| A27 | out_of_scope | Nhà xe cho mang xe máy lên xe không ạ, mình đi Hà Nội - Sa Pa tối mai | `ngoai_pham_vi`, HN → SP, 2026-12-08 | Lỗi A22 còn ở cả v1 và v2: dịch vụ ngoài vé người, reply phải nói rõ là không có |
| A28 | failure_prone | Đặt 2 vé Hà Nội đi Sa Pa chuyến 13h ngày 15/12 | time trống, missing `time` | Sai chiều trên tuyến Sa Pa (13:00 chỉ có ở SP→HN). Dataset v1.0 chỉ có ca sai chiều ở tuyến Đà Nẵng (A18), nên chưa biết T2 có tổng quát không |
| A29 | variation | cho e 2 ve sapa ve hn 1h chieu thu nam nay | `13:00`, 2026-12-10, missing trống | Kiểm rủi ro T2 quá chặt với cách viết giờ chưa có trong dataset ("1h chiều") |
