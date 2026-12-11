# Báo cáo cá nhân · Day 25 · P4

- MSSV: 2A202603325
- Nhóm: NHOM47
- Phần việc thực tế: vòng 3 kiểm bốn box khác ở lo3–lo4 trên máy P2, Task5/Job5 và Task6/Job6; sau đó theo giao việc Lead mở lại mỗi box một lần, xóa hai box ma và xoay hai Cyclist, đã Save cả hai job. Dùng bốn lượt xác minh và bốn lượt dự phòng để sửa; giữ các dòng ban đầu fixed=N làm lịch sử.
- Trạng thái: thao tác/Save và mỗi box mở lại một lần đã được xác nhận qua Lead. Lo3–lo4 mỗi lô đã dùng 7/7 lượt, không còn dự phòng. Camera cụ thể dùng để căn hướng chưa cung cấp. Cả bốn file CSV/JSON v2 đã khớp đủ SHA256 trên máy P1; đã nhập lo3_fixed.json và lo4_fixed.json, chạy lại báo cáo sau sửa một phần lo1–lo4. Chưa có xác minh độc lập cho sửa mới hoặc QC T6; đã nhận nhật ký vòng 2 lo5 và Lead xác nhận tổng3 lượt, mỗi box xem liên tục một lần; exit ticket chưa có báo cáo.

# Phiếu cá nhân · Day 25

Điền trong lúc làm, trước khi Coach công bố đáp án ở T7: một dòng cho T1 và cho lô bạn phụ trách ở mỗi vòng T4. Sau T7, tự đối chiếu rồi viết câu cuối.

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | | | |
| Lô của tôi ở vòng 1 | | | |
| Lô của tôi ở vòng 2 | lo5: đã xóa pp_id407 (Car), pp_id124/885 (Pedestrian), báo đã Save Job44 trên máy P3. | Nhật ký nhận qua Lead: không thấy vật trên camera, điểm mây tại vị trí là hàng rào hoặc bụi cây; mã E6, chưa báo mức độ. Bản nhãn nhận có 179 box, đúng ba box bị xóa so với nguồn182. | Lead xác nhận mỗi box xem liên tục một lượt, nhiều thao tác sửa; thực tế3 lượt, sáu dòng thao tác bổ sung đã đính chính opened=N. Lo5 còn hai lượt vòng3 cho P1 và một dự phòng. Chưa có QC độc lập; không mở lại theo prompt cũ. |
| Lô của tôi ở vòng 3 | Ban đầu thấy hai E6 và hai E1; sau đó mở lại mỗi box một lần để sửa theo Lead. Đã Save Job5/6, hết dự phòng hai lô. | lo3: xóa s03f14/p18 pp_id920/1142, xoay s05f12/p28 pp_id993/1236; độ đổi yaw được báo +174,3°. lo4: xoay s02f06/p7 pp_id584/1282, độ đổi yaw được báo −177,2°; xóa s03f52/p37 pp_id677/1372. Các quan sát trước sửa vẫn giữ trong nhật ký. | Bản v2 có 180/168 box; đủ CSV/JSON và hash đã kiểm tại P1; bản sửa và báo cáo sau sửa một phần đã cập nhật. Camera dùng để căn hướng cần bổ sung; chưa tự coi sửa đúng hoặc QC đạt, không mở thêm trong trần T4 đã hết. |
| Một cảnh báo của script mà tôi cho là nhầm | | | |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | | | |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu:

## Exit ticket

Trả lời ba câu ở cuối báo cáo `report/team/<MSSV>_<HoTen>.md`. Báo cáo nằm trong `submit-d25` của nhóm và dùng cùng hạn nộp URL fork trên LMS.

1. Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.
2. Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.
3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?
