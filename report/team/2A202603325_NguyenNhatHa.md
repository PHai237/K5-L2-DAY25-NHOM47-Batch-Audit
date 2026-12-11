# Báo cáo cá nhân · Day 25 · P4

- MSSV: 2A202603325
- Nhóm: NHOM47
- Phần việc thực tế: vòng 3 kiểm bốn box khác ở lo3–lo4 trên máy P2, Task5/Job5 và Task6/Job6; dùng đúng bốn lượt được duyệt, không mở thêm hoặc dùng dự phòng.
- Trạng thái: ghi từ biên nhận em gửi qua Lead. Phát hiện hai box ma và hai Cyclist ngược 180 độ; chưa sửa box nào. Không coi vòng 3 đã đạt chất lượng hoặc thay cho QC T6; phần vòng 2 và exit ticket chưa có báo cáo.

# Phiếu cá nhân · Day 25

Điền trong lúc làm, trước khi Coach công bố đáp án ở T7: một dòng cho T1 và cho lô bạn phụ trách ở mỗi vòng T4. Sau T7, tự đối chiếu rồi viết câu cuối.

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | | | |
| Lô của tôi ở vòng 1 | | | |
| Lô của tôi ở vòng 2 | | | |
| Lô của tôi ở vòng 3 | Cả bốn box được xem còn có lỗi: hai E6 và hai E1. Em chưa sửa box nào. | lo3: s03f14/p18, pp_id920/ServerID1142 không có vật theo LiDAR và cam01/cam03; s05f12/p28, pp_id993/1236 ngược 180 độ, các mục còn lại em nhận xét đúng. lo4: s02f06/p7, pp_id584/1282 ngược 180 độ, các mục khác chưa nêu; s03f52/p37, pp_id677/1372 không có vật theo cam01/cam03. | Lead quyết định xử lý các lỗi còn lại trong ngân sách. Bản xuất trên máy P2 được báo có 181/169 shape, hash đầu cb3566eee58d/ccfef095a722; cần chuyển file và hash đầy đủ để máy P1 tổng hợp. Không tự kết luận lỗi cả lô hoặc đã QC. |
| Một cảnh báo của script mà tôi cho là nhầm | | | |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | | | |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu:

## Exit ticket

Trả lời ba câu ở cuối báo cáo `report/team/<MSSV>_<HoTen>.md`. Báo cáo nằm trong `submit-d25` của nhóm và dùng cùng hạn nộp URL fork trên LMS.

1. Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.
2. Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.
3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?
