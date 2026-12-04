# Báo cáo duyệt · Nhóm 001 · Lab Day 20

**Đề nghị duyệt kết quả kiểm tra và quyết định Rework.** Hai export mới của Thư có SHA-256 khác nhau, chứa 161 track cho v05 và 63 track cho v06. Đã thay số liệu QC của lượt trước bằng mẫu gồm cả tám clip riêng.

| Chỉ tiêu | Kết quả |
|---|---|
| Dữ liệu | 10 clip × 20 frame. Tất cả 10 XML đọc được ở dạng track. |
| Mẫu hình học | 9 nhãn/clip riêng, tổng 72. Chọn ngẫu nhiên có seed, đơn vị kiểm là một hình của một track tại một frame đã ghi trong XML. |
| Lỗi chính xác nhận | Ít nhất 11/72 = 15,28%. Ngưỡng Rework của đề là trên 5%. |
| Phân bố lỗi trong mẫu | v01: 2 · v02: 3 · v03: 0 · v04: 2 · v05: 0 · v06: 3 · v07: 1 · v08: 0. |
| Giới hạn | Mẫu dùng để phát hiện lỗi hình học. Chưa kết luận mọi thuộc tính, đối tượng bỏ sót, độ lệch tâm 5 px hay ID switch của toàn lô. |

### Bằng chứng ảnh hưởng đến quyết định

- v01 f014, track ghi trong phiếu QC: hộp đèn khoanh bộ đếm. v02 f002 và f020: polygon vùng lái khoét quanh xe.
- v04 f008 và f011: hộp biển vẫn hiển thị trên người khi biển bị che.
- v06 f001: một hộp bao hai biển. v06 f010, f001 và v07 f007: polygon đi theo biên xe. Các lỗi này vẫn cần sửa dù nhóm đánh giá chung v05–v08 tốt.
- v09/v10 hiện chỉ có một bản mỗi clip. Inventory ghi nguồn track theo XML; cờ auto không chứng minh người gán đã hoặc chưa rà. Cần bản độc lập để đo đồng thuận và hòa giải thành team-gold.
- Cả 10 dòng sources.csv thiếu bằng chứng nguồn/quyền sử dụng. Chưa đủ điều kiện Release. Chưa có mã form được coach duyệt để phát hành guideline v1.

### Hồ sơ kèm theo

[Phiếu QC từng mẫu](../qc/qc2_sheet.csv) · [Danh sách lỗi](../qc/edge_cases.csv) · [Kiểm kê XML và SHA-256](../qc/export_inventory.csv) · [Trạng thái đồng thuận](iaa_report.md) · [Đánh giá pre-label](prelabel_report.md).

Ảnh đối chiếu nội bộ nằm tại evidence/qc_updated ở máy nhóm. Các lỗi hình học bên trên có quy tắc trong v0. Khi xét v1, ưu tiên làm rõ ranh vùng lái lúc xe che, thời điểm đặt outside khi biển khuất và cách tách bộ đếm khỏi cụm đèn. Mã phê duyệt, chỉ số sau sửa và kết quả kiểm lại phải lấy từ vòng thực hành tương ứng.

### Kết quả xử lý overlap tự động

Đã xử lý 40/40 frame ở v09 và v10, tổng 300 track. Trong 186 hộp đèn của export và 124 hộp YOLO, có 50 cặp khớp ở IoU ≥ 0,5 (F1 gộp 0,3226). Đã xuất hai XML để duyệt và nhật ký 23 đề xuất màu cho v10. Đây là đối chiếu hai nguồn dự đoán. Quyết định toàn lô vẫn là Rework theo mẫu QC 72 nhãn. Xem phương pháp và số liệu theo clip trong [báo cáo đồng thuận](iaa_report.md).

## Phụ lục diễn tập đã hoàn thành

[Báo cáo mô phỏng hai vòng](../simulation/README.md) gồm bốn tác nhân, hai clip tổng hợp, phép đo theo từng cặp và ba đề xuất guideline. Quyết định thực tế của lô là **Rework**.
