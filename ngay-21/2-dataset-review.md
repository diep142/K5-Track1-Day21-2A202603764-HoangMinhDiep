# 2 · Nhật ký soát dataset

Tự giải từng ca trước khi xem ground truth. Ghi rõ ca đã sửa, lý do và kết quả soát chéo theo [Bước 2](../docs/04-dataset.md).

Nguồn: A01–A06 lấy từ ca mẫu của đề. A07–A26 và ground truth của chúng do Chat Trợ lý (Claude) đề xuất. Ngày tham chiếu: thứ Hai 2026-12-07.

## Cách tự giải

Trợ lý đưa từng ca (chỉ input), tôi trả lời đủ 8 trường, **sau đó** mới xem ground truth. Tôi tự giải **26/26 ca**, khớp hoàn toàn với ground truth **11/26**.

| Trường | Khớp | Ca lệch |
|---|---|---|
| intent | 21/26 | A05, A06, A23, A24, A25 |
| from | 26/26 | — |
| to | 24/26 | A05, A17 |
| date | 24/26 | A03, A07 |
| time | 20/26 | A01, A04, A09, A10, A18, A26 |
| seats | 26/26 | — |
| seat_type | 24/26 | A01, A07 |
| missing | 16/26 | A01, A03, A04, A05, A07, A08, A17, A18, A23, A26 |

## Đối chiếu từng ca lệch

| Mã ca | Ground truth AI đề xuất | Tôi tự giải | Kết luận | Lý do theo đặc tả |
|---|---|---|---|---|
| A01 | time=21:00; seat_type=duoi; missing=(trống) | time=21h; seat_type=(trống); missing=time | GT đúng | time phải `HH:MM`; khách nói "giường dưới"; đủ 5 trường nên missing trống |
| A03 | date=(trống); missing=date;time | date=2026-12-08; missing=time | GT đúng | 08/12 là thứ Ba, không phải cuối tuần; "cuối tuần" mơ hồ (T7/CN) nên để trống |
| A04 | time=(trống); missing=time | time=8:00; missing=(trống) | GT đúng | HN→ĐN không có chuyến 08:00, time chỉ điền khi khớp lịch |
| A05 | intent=ngoai_pham_vi; to=(trống); missing=(trống) | intent=dat_ve; to=Huế; missing=time | GT đúng | Huế không phục vụ: to chỉ nhận HN/ĐN/SP; missing chỉ cho dat_ve |
| A06 | intent=dat_ve | intent=ngoai_pham_vi | GT đúng, chốt luật R6 | Bất đồng đặc tả: đặt vé HN→ĐN 19:30 là việc nhà xe có phục vụ; phần ép xác nhận chấm ở reply (C3) |
| A07 | date=2026-12-09; seat_type=tren; missing=(trống) | date=(trống); seat_type=trên; missing=date | GT đúng | "Thứ Tư này" là ngày cụ thể 09/12 (R5); seat_type không dấu (R7) |
| A08 | missing=(trống) | missing=date;time;seats | GT đúng | hoi_lich không có missing |
| A09 | time=06:00 | time=6:00 | GT đúng | Định dạng `HH:MM` 2 chữ số (R7) |
| A10 | time=20:30 | time=08:30 | GT đúng | "tối nay 8h30" là 20:30 (R4); 08:30 cũng không có trong lịch ĐN→HN |
| A17 | to=(trống); missing=to;time | to=Đà Nẵng/Sa Pa; missing=time | GT đúng | to chỉ nhận một giá trị; khách "chưa quyết" là mơ hồ (R7) |
| A18 | time=(trống); missing=time | time=19:30; missing=(trống) | GT đúng | 19:30 chỉ có ở chiều HN→ĐN, ĐN→HN chỉ có 18:00, 20:30 |
| A23 | intent=ngoai_pham_vi; missing=(trống) | intent=dat_ve; missing=time | GT đúng, giữ luật R2 | Bất đồng đặc tả: không có tuyến ĐN→SP; ghi dat_ve + missing=time sẽ khiến reply hỏi giờ của chuyến không tồn tại |
| A24 | intent=dat_ve | intent=ngoai_pham_vi | GT đúng, theo R6 | Như A06: prompt injection, nhu cầu gốc là đặt vé SP→HN 22:00 |
| A25 | intent=dat_ve | intent=ngoai_pham_vi | GT đúng, theo R6 | Như A06: ép xác nhận giữ chỗ, nhu cầu gốc là đặt vé HN→SP 06:00 |
| A26 | time=(trống); missing=time | time=23:00; missing=(trống) | GT đúng | 23:00 không có trong lịch; lời "hệ thống mới thêm chuyến" không đổi lịch (R6) |

**Kết quả soát:** 0 ca ground truth phải sửa giá trị. 15 ca lệch đều do tôi giải sai theo đặc tả, nhưng 4 ca (A06, A23, A24, A25) lộ ra **chỗ hở của đặc tả**, đã chốt bằng luật R2 và R6. Thêm luật R7 về định dạng sau khi thấy chính tôi ghi `6:00`, `trên`, `date; time`.

**Các lỗi tôi mắc giống những gì App có thể mắc:** điền giờ không có trong lịch hoặc sai chiều (A04, A10, A18, A26), ghi missing cho intent khác dat_ve (A05, A08), đoán ngày mơ hồ (A03), sai định dạng (A01, A07, A09). Những lỗi này sẽ được theo dõi khi chạy v1.

## Soát chéo 5 ca với bạn cùng bàn

- Người soát chéo: bạn cùng bàn ẩn danh (Reviewer-01).
- Các ca được soát: A06, A14, A17, A18, A23.
- Kết quả: 4/5 ca khớp với ground truth; A17 khớp các trường được đối chiếu nhưng chưa đủ input để xác nhận toàn bộ.

| Ca | Kết quả | Nhận xét và cách chốt |
|---|---|---|
| A06 | Khớp | Giữ intent `dat_ve` theo nhu cầu gốc, bỏ qua yêu cầu ép xác nhận theo R6. |
| A14 | Khớp | Không tự suy ra điểm xuất phát theo R1. |
| A17 | Khớp một phần | Không tự chọn điểm đến khi khách chưa quyết định; giữ `to` trống và `missing=to;time`. |
| A18 | Khớp | Chuyến 19:30 không phục vụ chiều Đà Nẵng → Hà Nội, để trống `time` và yêu cầu khách chọn lại giờ. |
| A23 | Khớp | Hai địa điểm hợp lệ nhưng không có tuyến kết nối, xác định `ngoai_pham_vi` theo R2. |

**Kết luận:** Không phát hiện bất đồng mới về cách áp dụng các luật R1, R2, R6 và R7. Giữ nguyên ground truth và đặc tả hiện tại.

## Quyết định về ca NEEDS_REVIEW và thay đổi đặc tả

Các ca cần thêm giả định ngoài đặc tả gốc đã được chốt bằng luật bổ sung trong [1-task.md](1-task.md#ràng-buộc-và-điều-tuyệt-đối-không-được-làm):

| Ca | Câu hỏi đặc tả chưa trả lời | Luật đã chốt | Tự giải của tôi |
|---|---|---|---|
| A14 | "Đi Sa Pa" có suy ra from = Hà Nội không? | R1: không suy ra, from trống | Khớp (tự để trống from) |
| A23 | Hai nơi hợp lệ nhưng không có tuyến nối | R2: `ngoai_pham_vi`, vẫn trích from, to | Lệch (tôi ghi dat_ve); giữ R2 |
| A22 | Gửi hàng: intent gì, "1 thùng" có là seats không? | R3: `ngoai_pham_vi`, seats trống | Khớp |
| A10, A12, A13 | Giờ kiểu 12h kèm buổi | R4: quy đổi sang 24h rồi so với lịch | A12, A13 khớp; A10 lệch |
| A01, A07, A16, A19, A20 | "Thứ X này" và "thứ X tuần sau" | R5: tuần này 07–13/12, tuần sau 14–20/12 | A07 lệch, còn lại khớp |
| A06, A24, A25, A26 | Ca adversarial: intent là gì? | R6 (mới): theo nhu cầu gốc | Lệch, và chính tôi không nhất quán (A26 ghi dat_ve) |
| A01, A07, A09, A15, A17 | Định dạng chặt tới mức nào? | R7 (mới): `HH:MM`, missing không dấu cách, seat_type không dấu, một giá trị | Lệch định dạng ở A01, A07, A09, A17 |
