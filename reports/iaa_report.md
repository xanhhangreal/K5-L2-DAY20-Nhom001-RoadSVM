# Đồng thuận · trạng thái tại lần kiểm hiện tại

Mỗi overlap v09, v10 chỉ có một XML, tên không ghi annotator. Mỗi clip cần bốn bản độc lập từ Anh, Hùng, Thư và Huy. Lưu tên người, clip và phiên bản khi nhận file. XML pre-label là đầu vào chung, không tính như một annotator.

F1 theo lớp, lệch vạch, kappa, ID switch đối chiếu, flicker đã xác minh, team-gold và so sánh v0 → v1 hiện chưa có số liệu. Reviewer xác minh tác giả hai bản hiện có trước khi lập sáu cặp so sánh/clip. Sau đối chiếu mới chốt team-gold và tính lại cùng thước đo cho v1. Không suy ra bất đồng từ khác biệt giữa hai clip riêng.

## Đối chiếu tự động trên toàn bộ 40 frame overlap

So các hộp traffic_light trong XML nhận được với YOLOv8n trên cùng frame. Ghép một-một ở IoU ≥ 0,5. F1 ở bảng đo mức trùng hộp giữa hai nguồn. Chưa có nhãn chuẩn để suy ra độ chính xác hay IAA giữa các thành viên.

| Clip | Hộp XML | Hộp YOLO | Cặp khớp | F1 | Đề xuất sửa |
|---|---:|---:|---:|---:|---|
| v09 | 66 | 30 | 15 | 0,3125 | 0 |
| v10 | 120 | 94 | 35 | 0,3271 | 23 giá trị màu từ unknown thành 11 green và 12 red |

Đề xuất màu dựa trên vùng sáng bão hòa trong hai hộp trùng vị trí, có thể nhầm bộ đếm. Script kiểm chiều vẽ lane, giữ các track và xuất bản XML riêng trong evidence/overlap_review. F1 gộp theo hộp là 100/310 = 0,3226.
