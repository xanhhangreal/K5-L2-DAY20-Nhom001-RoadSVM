# Kết quả thử pre-label · v01

Chạy YOLOv8n COCO trên 20 frame của v01, clip riêng có giao lộ ban đêm. CPU, imgsz 1280, confidence tối thiểu 0,25. Giữ hai đầu ra thô traffic light và stop sign để kiểm thử. Hộp, lớp và điểm tin cậy nằm trong evidence/v01_yolov8n.json.

Model trả 33 hộp trên 19/20 frame, gồm 32 traffic light và 1 stop sign. Đây là số phát hiện theo frame. Model được chạy ở chế độ phát hiện, nên chưa có track ID, số ID switch hay tỉ lệ giữ/sửa/xoá trên 10 track.

| Frame | Quan sát | Kết quả đối chiếu |
|---|---|---|
| v01 f010 | Hộp duy nhất bao phần bộ đếm phía trên cụm đèn sát lề phải. | Bỏ sót thân cụm đèn chính và biển cấm rẽ bên phải. |
| v01 f014 | Không có hộp ở ngưỡng đã thử. | Bỏ sót cụm đèn xanh lớn sát lề phải và cụm đèn đỏ bên dưới, lệch sang trái. |

**Chốt cho vòng 1** · Gán thủ công theo labels.json. Trong phép thử này, hộp đèn thiếu và có trường hợp khoanh nhầm bộ đếm. Model không cung cấp màu đèn, các lớp mặt đường hay độ phủ nhóm biển cần thiết. Kết quả YOLO được giữ làm minh chứng nội bộ. Nếu nhóm dùng gói pre-label dự phòng của lớp, đánh giá trên đúng định dạng track của gói và cập nhật lại báo cáo trước khi sử dụng.

## Bảng đánh giá pre-label sau khi ghép track

Mẫu kiểm là 10 track đầu (ID 0–9) trong XML v01. Kiểm hình ở frame đầu mỗi track để đề xuất thao tác cho người gán. Mỗi ID được tính một lần. Đây là đánh giá sơ bộ trước khi sửa trên CVAT.

| Đề xuất | ID | Số track | Tỉ lệ | Bằng chứng |
|---|---|---:|---:|---|
| Giữ nguyên | — | 0 | 0% | Chưa có track nào trong mẫu đủ căn cứ để chấp nhận cả hình và thuộc tính ngay. |
| Sửa | 1, 4, 5, 9 | 4 | 40% | ID 4 khoanh vùng sáng ở giao lộ, cần chỉnh sát vỏ đèn và gán màu. ID 1, 5, 9 bám cùng cụm nhìn nghiêng, cần kiểm hướng mặt và nối lại ID. |
| Xoá | 0, 2, 3, 6, 7, 8 | 6 | 60% | ID 0 khoanh chi tiết trên nền tòa nhà bên trái. Năm ID còn lại bám bộ đếm phía trên đèn xanh bên phải. |

**Bỏ sót, tính riêng:** tại f010 thiếu thân cụm đèn xanh gần lề phải và biển cấm rẽ. Tại f014 thiếu cụm đèn đỏ phía bên phải giao lộ. Đây là các vị trí quan sát, không dùng để suy ra recall của cả clip.

**Độ ổn định ID:** cùng bộ đếm bị tách thành chuỗi ID 2 → 3 → 6 → 7 → 8 (4 lần đổi ID trên đối tượng nhận nhầm). Số ID switch của đèn giao thông thật trên toàn clip cần đối chiếu track chuẩn.

**Phương án hiện dùng:** đã chạy YOLOv8n cho lớp traffic_light trên 200 frame, tạo 219 hộp. Bốn lớp lane, road_curb, drivable, traffic_sign được gán thủ công. Với clip riêng đã nạp XML, người gán rà từng track trước khi dùng. Hai task overlap của Xuân Anh bắt đầu trống để gán độc lập. Kết quả ở bảng chỉ áp dụng cho mẫu v01 ban đêm.
