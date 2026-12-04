# Guideline v1 · Kịch bản mô phỏng

Kế thừa năm lớp, thuộc tính, hình học và quy tắc vòng đời của [guideline v0](../../guidelines/guideline_v0.md). Ba thay đổi dưới đây dùng riêng trong diễn tập. Trạng thái Approve trong bảng do kịch bản đặt ra.

| Form mô phỏng | Bằng chứng từ QC vòng thật | Quy tắc v1 dùng trong diễn tập | Phạm vi cần rà | Trạng thái mô phỏng |
|---|---|---|---|---|
| SIM-CR-01 | v01 f014, hộp khoanh bộ đếm | Khoanh thân cụm đèn điều khiển. Khi bộ đếm có vỏ tách riêng, loại vỏ đếm khỏi hộp. Dùng unknown nếu chưa xác định được màu của cụm. | Các track traffic_light gần bộ đếm | Approve |
| SIM-CR-02 | v06 f001, một hộp chứa hai tấm biển | Mỗi tấm có biên vật lý riêng nhận một hộp và một track, kể cả khi gắn cùng cột. | Các traffic_sign chồng theo chiều dọc | Approve |
| SIM-CR-03 | v02 f002 và f020, biên vùng lái bám theo xe | Dùng phần ranh mặt đường nhìn thấy ở hai bên vật che và frame lân cận để nối biên; đánh dấu ca khó khi không xác định được ranh. | Các polygon drivable có xe che | Approve |

Nhật ký diễn tập: SIM-CR-01 làm rõ đèn/bộ đếm; SIM-CR-02 tách biển; SIM-CR-03 làm rõ mặt đường bị che. Người duyệt thực tế và mã form lớp chưa có trong hồ sơ.
