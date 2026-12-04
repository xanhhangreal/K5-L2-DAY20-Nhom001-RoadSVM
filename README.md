# Nhóm 001 · Road/SVM

[Bản bàn giao sau duyệt](reports/final.md) · [Quyết định QC](reports/decision.md) · [Cấu hình CVAT](labels.json)

Bộ thực hành gồm 10 clip giao thông Việt Nam, 20 frame/clip và 5 lớp phần tử đường.

| Thư mục | Nội dung |
|---|---|
| guidelines/ | Quy tắc gán nhãn một trang, bản chỉnh sửa và nhật ký thay đổi |
| notebooks/ | Notebook Kaggle xuất pre-label cho 5 lớp |
| scripts/ | Công cụ tái tạo mẫu kiểm tra từ frame và export cục bộ |
| qc/ | Phiếu QC, ca khó, kiểm kê XML |
| reports/ | Báo cáo duyệt, kết quả pre-label, IAA và quyết định bàn giao |

## Phân công

| Thành viên | Clip riêng | Gán độc lập |
|---|---|---|
| Nguyễn Xuân Anh | v01, v02 | v09, v10 |
| Hùng | v03, v04 | v09, v10 |
| Thư | v05, v06 | v09, v10 |
| Huy | v07, v08 | v09, v10 |

## Tái tạo bằng chứng

Đặt frame trong frames/v01 … frames/v10 và bản XML nhận được trong anotations/ theo tên ở [bảng kiểm kê](qc/export_inventory.csv). Chạy `python scripts/qc_sample.py` với Pillow và NumPy. Script sinh bảng mẫu và ảnh đối chiếu trong evidence/qc_updated/. Phiếu QC đã chấm nằm ở qc/qc2_sheet.csv. Video, ảnh và XML gốc được lưu nội bộ.

[Xem Phụ lục kiểm thử quy trình](appendix/workflow-testing/README.md). Phụ lục dùng dữ liệu tổng hợp và số liệu từ kịch bản kiểm thử.
