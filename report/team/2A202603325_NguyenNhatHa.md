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


## Cập nhật kết quả cuối trước khóa

P4 đã QC 10 box lo6, tất cả OK trên đúng mẫu seed NHOM47. Nhóm có60/60OK, tổng35 lượt T4. Các câu “chờ xuất/chưa nhận QC” phía trên là trạng thái khi ghi lượt thực hành; hiện đã nhận đủ sáu bản Save và QC. Fix log vẫn chưa xác nhận recheck độc lập từng phép sửa. Quyết định ban đầu đã duyệt: Release lo1/2/3/5, Hold lo4/6.

### Exit ticket — dự thảo để thành viên đọc và duyệt

1. Lỗi một box như E6 có thể là vật không tồn tại tại một vị trí; không suy thành L-* của cả class. Ví dụ L-SIZE Car lo4 còn133/133 ngoài khoảng H2, trung vị cạnh3,5398/1,4863/1,2741m so với đối chứng4,03815/1,73615/1,4958m. Nhóm chưa đủ mẫu xác nhận đúng giả thuyết2/3, nên giữHold thay vì khẳng định đã có lỗi cả lô hoặc tự co giãn.
2. Giữ hay hoàn tác cần đối chiếu số trước/sau, phiên bản xuất, quan sát và người khác xác minh; số box giảm hoặc cờ biến mất chưa chứng minh sửa đúng. Ví dụ phần em tham gia: lo3:183→180, lo4:170→168 box sau P3/P4; pp993/584 đổi yaw+174,3°/−177,2°. QC lo3/lo4 do P2 kiểm11/11 mẫu đềuOK, không tự điền rechecked cho hai sửa hướng. Nếu chỉ số xấu hơn hoặc quan sát không ủng hộ, cần giữ bản trước và xem xét hoàn tác; nhóm chưa báo đã thực hiện một lần hoàn tác nào nên không tự ghi có.
3. Nếu sau sửa chỉ còn7 box đủ điều kiện QC trong50m, xem hết7, bù mẫu lô khác nếu có để đủ60, chọnHold và ghi qc_shortfall trong diagnosis.json cùng số thực tế ở decision.md. GiữHold tới nộp theo hướng dẫn T6.

### Nội dung cá nhân còn cần bổ sung

- Một cảnh báo script em thực sự cho là nhầm, kèm frame/ID và bằng chứng; nếu chưa kiểm thì ghi chưa kiểm. Không lấy QC60/60 để tự gọi mọi cảnh báo là nhầm.
- Một quyết định em đã đổi sau khi xem, hoặc xác nhận em chưa đổi; không viết tình huống giả.
- Sau T7/T8: điều bỏ sót và vì sao giữ/đổi quyết định. Chưa nhận nội dung thực tế để điền.
