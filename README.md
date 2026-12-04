# Nhóm 001 · Lab Day 20 Road/SVM

Thư mục nộp hiện có 10 video và 200 frame. Data lead xác minh nguồn và phân loại cảnh trước khi tạo task. Nhóm chọn v09 và v10 làm hai overlap clip. Mã c01–c10 trong bảng nguồn tương ứng với v01–v10 trên đĩa.

## Phân công vòng 1

| Thành viên | Vai | Clip riêng | Overlap | Việc chính | Đầu ra |
|---|---|---|---|---|---|
| Nguyễn Xuân Anh | Annotator A kiêm Data lead | v01, v02 | v09, v10 | Kiểm nguồn, cấu hình CVAT, xác minh v09 và v10 cùng Reviewer, gán hai overlap và clip riêng | sources.csv, contact sheet nội bộ, CVAT XML bản A |
| Hùng | Annotator B kiêm pre-label | v03, v04 | v09, v10 | Chạy thử một clip, kiểm 10 track đầu, gán hai overlap và clip riêng | prelabel_report.md, CVAT XML bản B |
| Thư | Reviewer | v05, v06 | v09, v10 | Kiểm chéo, đo IAA trên các bản độc lập, chốt team-gold và kiểm QC2 | iaa_report.md, team-gold XML, qc2_sheet.csv, decision.md |
| Huy | Guideline owner | v07, v08 | v09, v10 | Đối chiếu Road v2.0, tổ chức gán thử, quản lý form và tổng hợp bài nộp | guideline v0/v1, edge_cases.csv, changelog.md, present.pdf |

Mỗi người gán 2 clip riêng và gán độc lập cả v09 lẫn v10, tổng 4 clip (80 frame/người). Tạo 4 task CVAT độc lập cho mỗi clip overlap và giữ riêng từng bản xuất để đo IAA. Reviewer kiểm chéo clip riêng của người khác.

Vòng 2, A chuyển sang Reviewer, Reviewer sang Guideline owner, Guideline owner sang vai annotator. B chuyển sang kiểm chéo và đối chiếu bằng chứng theo điều phối của Reviewer mới. Chốt guideline v1 theo form đã duyệt, sửa các track ảnh hưởng và đo lại trên đúng hai clip với cùng cách tính.

## Mốc bàn giao

1. Trước CVAT, ghi đủ bằng chứng nguồn và xác nhận 4 loại cảnh. Xem lại 20 frame từng clip và kiểm v09, v10 theo tiêu chí overlap của đề.
2. Trước gán độc lập, gán thử 3 frame, chốt cấu hình nhãn và pre-label.
3. Trước vòng 2, lưu XML v0, đo F1, kappa, độ lệch vạch, ID switch và flicker. Ghi ít nhất 5 ca và gửi ít nhất 3 form.
4. Sau vòng 2, lưu XML v1 và team-gold, so số v0/v1, kiểm ít nhất 60 nhãn và QCD-25–27, viết memo và hoàn thành 5 slide.
5. Nộp bộ đầy đủ trong Drive lớp. Repo riêng tư dùng để theo dõi việc và chia sẻ tài liệu. Video, frame, bảng nguồn thực tế, XML gắn với dữ liệu và ảnh bằng chứng lưu trong Drive lớp. Ảnh dùng chung cần che mặt, biển số và tọa độ GPS.

Tên thành viên được ghi trong từng issue. Dùng username GitHub để cấp quyền truy cập và gán issue trên GitHub.
