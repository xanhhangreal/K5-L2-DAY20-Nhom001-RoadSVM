# Kết quả thử pre-label · v01

Chạy YOLOv8n COCO trên 20 frame của v01, clip riêng có giao lộ ban đêm. CPU, imgsz 1280, confidence tối thiểu 0,25. Giữ hai đầu ra thô traffic light và stop sign để kiểm thử. Hộp, lớp và điểm tin cậy nằm trong evidence/v01_yolov8n.json.

Model trả 33 hộp trên 19/20 frame, gồm 32 traffic light và 1 stop sign. Đây là số phát hiện theo frame. Model được chạy ở chế độ phát hiện, nên chưa có track ID, số ID switch hay tỉ lệ giữ/sửa/xoá trên 10 track.

| Frame | Quan sát | Kết quả đối chiếu |
|---|---|---|
| v01 f010 | Hộp duy nhất bao phần bộ đếm phía trên cụm đèn sát lề phải. | Bỏ sót thân cụm đèn chính và biển cấm rẽ bên phải. |
| v01 f014 | Không có hộp ở ngưỡng đã thử. | Bỏ sót cụm đèn xanh lớn sát lề phải và cụm đèn đỏ bên dưới, lệch sang trái. |

**Chốt cho vòng 1** · Gán thủ công theo labels.json. Trong phép thử này, hộp đèn thiếu và có trường hợp khoanh nhầm bộ đếm. Model không cung cấp màu đèn, các lớp mặt đường hay độ phủ nhóm biển cần thiết. Kết quả YOLO được giữ làm minh chứng nội bộ. Nếu nhóm dùng gói pre-label dự phòng của lớp, đánh giá trên đúng định dạng track của gói và cập nhật lại báo cáo trước khi sử dụng.
