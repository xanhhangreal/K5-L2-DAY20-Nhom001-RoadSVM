# Gán thử 3 frame · Day 20

Bản nhãn nháp gồm 10 hình trên ba frame riêng, giữ sạch v09/v10 cho vòng gán độc lập. File nội bộ: evidence/pilot_3_frames_cvat.xml (CVAT for images 1.1). Dùng một task thử chứa đúng ba ảnh gốc, áp dụng labels.json, rồi nạp XML. Toạ độ được đối chiếu trên ảnh cục bộ, cần người trong nhóm kiểm lại trên CVAT.

| Frame | Hình gán thử | Điểm cần kiểm |
|---|---|---|
| v01_010.jpg | 1 lane, 1 traffic_light, 1 traffic_sign | Chói đèn làm khó xác định mép vỏ. Khoanh vỏ đèn, bỏ quầng sáng. |
| v04_010.jpg | 2 traffic_sign | Kiểm khung sát mép biển tròn trên cầu và biển sang đường. Xe che nhiều mặt đường, tránh suy đoán mép đường khi thiếu mốc. |
| v07_010.jpg | 2 road_curb, 1 drivable, 1 traffic_light, 1 traffic_sign | Tách mép bó vỉa khỏi vùng xe đi được. Kiểm ranh vùng qua giao lộ và cụm đèn cạnh bộ đếm. |

**Cấu hình vòng thử** giữ năm lớp trong labels.json. Cờ occluded của CVAT dùng cho phần tử bị che. Giữ color của traffic_light ở dạng mutable để đổi tại keyframe. Các đề xuất thay đổi sau khi nhóm chốt v0 đi qua form của lớp.

**Nguồn và duyệt** sources.csv vẫn chưa có bằng chứng quyền sử dụng cho ba clip mẫu. Các nhãn thử lưu nội bộ. Data lead xác minh nguồn trước khi nạp ảnh vào CVAT lớp. Các ví dụ này do trợ lý gán thử, nhóm vẫn cần kiểm chéo và ghi lại cách hiểu của từng người.
