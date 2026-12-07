# 5 · Cải thiện và quyết định

Theo [Bước 5](../docs/07-improve.md), chỉ sửa prompt một lần và chạy lại toàn bộ dataset bằng cùng model và cách chấm.

## Thay đổi và bằng chứng

Prompt v2: [prompts/app-v2.md](prompts/app-v2.md). Giữ nguyên v1 và chỉ thêm 2 khối. Cùng model GPT 6-2, chat mới, cùng 3 lô 26 ca, cùng script chấm và cùng prompt Judge.

| | T1 · Định nghĩa `missing` | T2 · Đưa bảng giờ chạy vào prompt |
|---|---|---|
| Nhóm lỗi | G1 thừa `seat_type` (13 ca), G2 missing cho intent khác `dat_ve` (6 ca), kỳ vọng kéo theo G4 (reply hỏi giường) | G3 nhận giờ không có trong lịch (3 ca, đều CF2) |
| Mã ca | A02, A03, A06, A12–A17, A19, A21, A24, A25; A05, A08, A09, A20, A22, A23 | A04, A18, A26 |
| Giả thuyết | Prompt v1 không định nghĩa tập trường của missing, cũng không nói missing chỉ dùng cho `dat_ve` | Prompt v1 không có giờ chạy, nên model không thể biết giờ nào không tồn tại |
| Thuộc loại | Prompt (đặc tả đầu ra) | Prompt (tri thức) |
| Kỳ vọng | `ok_missing` từ 4/26 lên ≥ 22/26; C5 tăng mạnh | `ok_time` 26/26; critical 3 → 0 |
| Trade-off / rủi ro thụt lùi | Reply có thể bỏ hẳn câu hỏi loại giường (chấp nhận được); với `ambiguous`, model có thể đổi cách hỏi | Model có thể quá chặt, bỏ trống giờ hợp lệ viết kiểu 12h (A02 "10h đêm", A10 "8h30 tối", A21 "9h tối"); reply dài hơn 2 câu khi kèm các giờ có thật (C4 mức 1) |

Không sửa ở lần này: G5 (`to=Huế`, 1 ca), việc prompt không ghi ngày hôm nay (date v1 vẫn đúng 26/26), định dạng. Lý do: lab chỉ cho đổi một lần, áp dụng 1–2 thay đổi có tác động lớn nhất.

## So sánh v1 và v2

<!-- Theo tiêu chí, nhóm tình huống, critical failures, quality bar. -->

## Ca cải thiện và ca thụt lùi

<!-- Liệt kê mã ca cho cả hai nhóm. -->

## Quyết định

<!-- Ship, Iterate hoặc Revert theo đúng luật đã commit; giải thích. -->

## Dataset v1.1

<!-- Ghi ít nhất 2 mã ca mới được bổ sung sau khi so sánh. Không tính các ca này vào bảng so v1 và v2. -->
