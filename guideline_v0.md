# Guideline v0 · Gán nhãn video giao thông
Day 20 · Camera trước · 20 frame/clip · Vòng gán độc lập

## 1. Năm lớp dùng trong vòng 1
Nhóm chọn lane cho cảnh có vạch rõ hoặc mờ, drivable cho hẻm thiếu vạch, traffic_light cho giao lộ traffic_sign cho đoạn nhiều biển và road_curb để xác định mép đường ở đoạn thiếu vạch. Đây là lựa chọn theo yêu cầu thu thập. Cách vẽ và thuộc tính bên dưới dựa trên Road v1.0 được cung cấp. Khi có contact sheet, kiểm lại độ phủ và đối chiếu với Road v2.0 của lớp trước khi tạo task.

| Lớp | Hình học | Cách gán | Thuộc tính |
|---|---|---|---|
| **lane** | Polyline | Vẽ trên tâm vệt sơn từ gần ra xa, lệch tối đa 5 px. Mỗi vạch đứt là một đường. Dừng ở điểm cuối còn thấy. | position, style, color, kind. |
| **road_curb** | Polyline | Vẽ theo ranh giới giữa mặt đường và vỉa hè hoặc lề ở đoạn không có vạch sơn đánh dấu mép. Dừng ở điểm cuối còn thấy. Nếu mép được đánh dấu bằng vạch sơn, gán vạch đó là lane. | Cờ occluded theo quy tắc track. |
| **drivable** | Polygon | Bao mặt đường xe có thể đi nếu đường trống. Loại lề, vỉa hè, dải đỗ và capo. Giữ phần mặt đường dưới xe khác trong polygon. | area_type (direct / alternative). |
| **traffic_light** | Rectangle | Hộp sát vỏ mỗi cụm đèn cao từ 8 px, bỏ cần treo. Chọn off khi xác định đèn tắt, unknown khi thấy cụm nhưng khó đọc màu. | color, type, facing. |
| **traffic_sign** | Rectangle | Hộp sát mép mỗi tấm biển cao từ 8 px, bỏ cột. Tách biển phụ. Bỏ qua hình biển in trên xe và ảnh phản chiếu. |facing.|

## 2. Năm quy tắc cho track trong CVAT
1. **Giữ ID.** Một phần tử vật lý giữ cùng ID trong clip dù vị trí hoặc kích thước thay đổi. Vẽ ở keyframe, xem lại các frame nội suy và thêm keyframe tại chỗ hình bắt đầu lệch.
2. **Bị che.** Khi vật còn thấy một phần, bật occluded tại frame đầu bị che và tắt khi thấy rõ trở lại. Với vạch, chỉ nối qua xe nếu hai đầu vạch và hướng tuyến đủ để nhận ra cùng vạch.
3. **Dừng hiển thị.** Tại frame đầu vật ra khỏi hình hoặc bị che hoàn toàn, đặt outside để CVAT ngừng nội suy hình qua đoạn khuất. Khi vật xuất hiện lại, chỉ khôi phục ID nếu xác định được cùng vật qua vị trí và các mốc lân cận.
4. **Mở ID mới.** Tạo track khi phần tử xuất hiện lần đầu. Nếu thấy lại một phần tử sau chỗ che mà chưa đủ bằng chứng nối với track cũ, mở ID mới và ghi cả hai ID cùng khoảng frame vào edge_cases.csv.
5. **Đổi thuộc tính.** Đặt keyframe đúng frame đầu thấy thay đổi thật. Ví dụ, đèn đỏ ở f08 và xanh từ f09 thì đổi color tại f09. Xem lại các frame hai bên để phát hiện màu nhảy do chói hoặc nội suy sai.

## 3. Vùng bỏ qua và gán thử
Bỏ qua chữ giờ, tốc độ, GPS, capo và vết bẩn trên kính. Nếu chúng che phần tử đường, chỉ vẽ đến phần ranh giới xác định được. Xe và người chỉ là vật che trong bài này.

Trước vòng 1, chia 3 frame khác nhau để thử các ca: vạch mờ sau xe máy, đèn chói khó phân biệt off/unknown, ranh giới drivable ở hẻm thiếu vạch. Đây là ca cần kiểm chứng. Với mỗi ca thực gặp, ghi clip + frame, hai cách hiểu và ảnh minh họa đã che thông tin cá nhân. Mỗi người tự gán hai overlap clip; mọi thay đổi sau khi chốt v0 đi qua form và được coach duyệt trước khi đưa vào v1.
