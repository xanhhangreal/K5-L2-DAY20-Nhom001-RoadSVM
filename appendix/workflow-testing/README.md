# Phụ lục kiểm thử quy trình · Dữ liệu tổng hợp

**Trạng thái: đã chạy đủ kịch bản mô phỏng.** Hai chuỗi hình học nhân tạo dài 20 frame lấy tên SIM-v09 và SIM-v10 để tương ứng với phân công. Bốn tác nhân A1–A4 dùng seed cố định. Tọa độ và thuộc tính được sinh từ quỹ đạo tổng hợp, độc lập với ảnh thật và tên thành viên. Mỗi lớp có một đối tượng trong mỗi chuỗi.

| Chỉ số | v0 | v1 |
|---|---:|---:|
| F1 trung bình đều theo lớp, cặp và clip | 0,703 | 0,967 |
| Kappa màu đèn trên các hộp khớp | 0,559 | 0,958 |
| Độ lệch ngang giữa các điểm vạch tương ứng, px | 4,859 | 1,434 |
| ID switch, tổng 8 lượt tác nhân × clip | 29 | 3 |
| Flicker khi màu tham chiếu giữ nguyên, tổng 8 lượt | 24 | 4 |

Mỗi vòng có 6 cặp × 2 clip × 5 lớp. Với hộp và vùng, ghép khi IoU ≥ 0,5. Với đường, dùng ngưỡng dịch ngang 5 px. Ở v1, kịch bản chủ động giảm xác suất bỏ sót, sai màu, đổi ID và biên độ lệch tọa độ. Chênh lệch v0/v1 phản ánh các tham số này. F1 v1 trung bình so với tham chiếu tổng hợp đạt 0,983.

## Hồ sơ và tái lập

- [18 XML tổng hợp](SIM_exports.zip) gồm 16 bản tác nhân và 2 bản tham chiếu.
- [Các cặp theo lớp](SIM_pairs.csv), [ID switch và flicker](SIM_temporal.csv), [so sánh tham chiếu](SIM_reference_scores.csv).
- [Ba form, quyết định duyệt và guideline v1 mô phỏng](SIM_guideline_v1.md).
- Chạy `python scripts/simulate_rounds.py` tại thư mục gốc; cần NumPy và OpenCV.

## Quyết định duyệt dự án

**Hoàn thành diễn tập; dữ liệu thật vẫn Rework.** Mẫu thật có ít nhất 11/72 lỗi chính (15,28%). Mỗi overlap thật còn một XML, 10 dòng nguồn còn thiếu bằng chứng và hồ sơ chưa có phê duyệt thực của coach. Các chỉ số diễn tập không được dùng để đổi quyết định bàn giao thật. [Kết quả QC thật](../../reports/review.md)
