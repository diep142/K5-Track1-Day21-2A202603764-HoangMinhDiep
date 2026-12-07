# Nhật ký hỗ trợ AI

## Công cụ sử dụng

- **Chat Trợ lý:** Claude Code trong VS Code, hỗ trợ phân tích đề, xây dựng tài liệu và công cụ đánh giá.
- **Chat App:** GPT-6.2, sử dụng model cố định và chat riêng cho từng phiên bản.
- **Chat Giám khảo:** Sử dụng cùng một prompt Judge trong hai chat độc lập để đánh giá v1 và v2.

## Phân công và kiểm chứng

| Việc | AI làm gì? |Bạn làm gì?| Đã kiểm lại và sửa thế nào? |
|---|---|---|---|
| Đọc đề và xác định task | Tóm tắt yêu cầu, hỗ trợ soạn đặc tả | Chọn bài A, xem xét các ràng buộc và trường hợp biên | Đối chiếu với RUBRIC.md và CHECKPOINTS.md |
| Xây dựng dataset | Đề xuất 20 ca bổ sung và ground truth | Tự giải 26/26 ca trước khi xem đáp án | Đối chiếu 15 ca lệch, làm rõ R2, R6 và bổ sung R7. Giữ nguyên ground truth |
| Xây dựng rubric | Đề xuất tiêu chí, ngưỡng chất lượng và luật quyết định | Thực hiện vibe check 5 ca, xem xét và chốt rubric | Bổ sung C5, làm rõ CF2 và ngoại lệ hỏi loại giường. Commit rubric trước khi chạy v1 |
| Thực nghiệm v1 và v2 | Chat App sinh kết quả CSV | Thiết lập chat riêng, cố định model, chạy từng lô và lưu kết quả | Loại bỏ lần thử có rò rỉ đặc tả; chạy lại trong môi trường độc lập |
| Đánh giá tự động | Hỗ trợ viết script chấm điểm và tổng hợp kết quả | Chạy script, đối chiếu kết quả | Kiểm tra với script gốc của đề và kiểm tay 5 dòng công thức |
| Đánh giá critical và C4 | Hỗ trợ phân xử critical, chấm mẫu 8 reply C4 và đánh giá bằng Judge | Xem xét và chốt kết quả đánh giá | V1 có 3 critical, v2 không có critical. Nhãn C4 có AI hỗ trợ khớp Judge 8/8; ghi nhận giới hạn của rubric |
| Phân tích lỗi và cải tiến prompt | Hỗ trợ phân nhóm lỗi và soạn hai thay đổi cho prompt v2 | Xem xét nguyên nhân, chấp nhận phạm vi cải tiến và thực nghiệm lại | So sánh kết quả theo từng nhóm lỗi và kiểm tra các rủi ro đã xác định |
| Quyết định và mở rộng dataset | Hỗ trợ tổng hợp kết quả, đề xuất 3 ca kiểm thử mới | Chốt quyết định Ship theo quality bar đã đặt trước | Kiểm tra tính hợp lệ của dataset v1.1; không sử dụng ca mới để tính kết quả v1–v2 |
| Hoàn thiện báo cáo | Hỗ trợ soạn thảo và trình bày tài liệu | Đọc lại nội dung trước khi nộp | Đối chiếu số liệu với kết quả thực nghiệm và các giới hạn đã ghi nhận |

## Giới hạn khi sử dụng AI

- Mỗi phiên bản mới được thực nghiệm một lần, chưa đánh giá độ ổn định qua nhiều lần chạy.
- Prompt v2 được cải tiến dựa trên lỗi của dataset hiện tại nên vẫn có nguy cơ quá khớp với bộ kiểm thử.

AI được sử dụng để hỗ trợ xây dựng, thực nghiệm và phân tích. Tôi chịu trách nhiệm xem xét kết quả, chốt đặc tả, tiêu chí đánh giá và quyết định cuối cùng.