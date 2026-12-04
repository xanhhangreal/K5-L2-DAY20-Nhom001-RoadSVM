# Nhóm 001 · Lab Day 20 Road/SVM

Thư mục nộp hiện có 10 video và 200 frame. Data lead xác minh nguồn, phân loại cảnh và công bố hai overlap clip trước khi tạo task. Mã c01–c10 trong bảng nguồn tương ứng với v01–v10 trên đĩa.

## Phân công vòng 1

| Vai | Việc chính | Đầu ra |
|---|---|---|
| Annotator A kiêm Data lead | Kiểm nguồn, cấu hình CVAT, chọn hai overlap cùng Reviewer, gán hai overlap và clip riêng | sources.csv, contact sheet nội bộ, CVAT XML bản A |
| Annotator B kiêm pre-label | Chạy thử một clip, kiểm 10 track đầu, gán hai overlap và clip riêng | prelabel_report.md, CVAT XML bản B |
| Reviewer | Kiểm chéo, đo IAA trên các bản độc lập, chốt team-gold và kiểm QC2 | iaa_report.md, team-gold XML, qc2_sheet.csv, decision.md |
| Guideline owner | Đối chiếu Road v2.0, tổ chức gán thử, quản lý form và tổng hợp bài nộp | guideline v0/v1, edge_cases.csv, changelog.md, present.pdf |
| Annotator C nếu nhóm 5 người | Gán hai overlap và clip riêng | CVAT XML bản C |

Sau khi chốt overlap, sắp 8 clip riêng theo mã tăng dần. Nếu có 5 người, chia lần lượt A/B/C/Reviewer/Guideline owner theo số lượng 2/2/2/1/1. Nếu có 4 người, chia A/B/Reviewer/Guideline owner theo 3/3/1/1. Reviewer kiểm clip của người khác. Mỗi annotator có bản CVAT riêng cho mỗi overlap. Những người giữ vai Reviewer và Guideline owner chỉ phụ trách clip riêng trong vòng 1.

Vòng 2, A chuyển sang Reviewer, Reviewer sang Guideline owner, Guideline owner sang vai annotator. B và C (nếu có) đổi sang kiểm chéo hoặc đối chiếu bằng chứng theo điều phối của Reviewer mới. Chốt guideline v1 theo form đã duyệt, sửa các track ảnh hưởng và đo lại trên đúng hai clip với cùng cách tính.

## Mốc bàn giao

1. Trước CVAT, ghi đủ bằng chứng nguồn và xác nhận 4 loại cảnh. Xem lại 20 frame từng clip và chốt 2 overlap khó.
2. Trước gán độc lập, gán thử 3 frame, chốt cấu hình nhãn và pre-label.
3. Trước vòng 2, lưu XML v0, đo F1, kappa, độ lệch vạch, ID switch và flicker. Ghi ít nhất 5 ca và gửi ít nhất 3 form.
4. Sau vòng 2, lưu XML v1 và team-gold, so số v0/v1, kiểm ít nhất 60 nhãn và QCD-25–27, viết memo và hoàn thành 5 slide.
5. Nộp bộ đầy đủ trong Drive lớp. Repo riêng tư dùng để theo dõi việc và chia sẻ tài liệu. Video, frame, bảng nguồn thực tế, XML gắn với dữ liệu và ảnh bằng chứng lưu trong Drive lớp. Ảnh dùng chung cần che mặt, biển số và tọa độ GPS.

Mỗi thành viên nhận issue theo vai. Dùng tên hoặc tài khoản GitHub của thành viên khi chốt người phụ trách.
