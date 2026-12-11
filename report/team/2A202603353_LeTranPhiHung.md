# Báo cáo cá nhân · Day 25 · P3

- MSSV: 2A202603353
- Nhóm: NHOM47
- Phần việc thực tế: vòng 2 kiểm lo3–lo4 trên máy P2 và gửi nhật ký qua PR #1; vòng 3 kiểm bốn box khác ở lo1–lo2 trên máy P1, sửa hai Car và xóa một box ma; xác nhận Save Job89 và Job90.
- Trạng thái: ghi từ báo cáo thực tế của em và nhật ký PR #1; đã xuất lo1–lo2 sau Save và đo thay đổi; đã nhận bản xuất v2 lo3–lo4 từ máy P2, kiểm đủ hash và đo thay đổi so với nhãn gốc; chưa có QC độc lập sau sửa. Cyclist ServerID18186 còn chưa xác định vì điểm mây không rõ; các sửa mới ở vòng 3 chưa được người khác xác minh. Chưa coi là QC T6 hoàn tất; exit ticket còn chờ.

# Phiếu cá nhân · Day 25

Điền trong lúc làm, trước khi Coach công bố đáp án ở T7: một dòng cho T1 và cho lô bạn phụ trách ở mỗi vòng T4. Sau T7, tự đối chiếu rồi viết câu cuối.

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | | | |
| Lô của tôi ở vòng 1 | | | |
| Lô của tôi ở vòng 2 | Nhật ký PR #1 với 8 dòng lỗi/quan sát từ 6 lượt mở lo3–lo4 đã được gộp vào main. | Theo nhật ký PR: lo3 có box thừa và Pedestrian ngược hướng; lo4 có box thừa, một Car không thấy lỗi và box pp_id823 sai hướng/class/độ bao. | Cần xuất bản đã Save trên máy P2 và P4 xác minh. Chưa kết luận L-SIZE cả class Car từ các box này. |
| Lô của tôi ở vòng 3 | lo1: sửa Car pp_id565 và xóa box pp_id171 trên dải cỏ. lo2: chỉnh nhẹ Car18208; Cyclist18186 chưa rõ. | s03f21/p23 (pp_id565) lệch vị trí điểm mây; s01f29/p5 (pp_id171) nằm ở cỏ chia hai làn; s05f28/p25 (18208) hơi lệch; s05f28/p3 (18186) điểm mây không rõ nên em không gán/sửa. Đã Save Job89 và Job90. | Đã xuất bản sau Save và đo các thay đổi lo1–lo2; giữ Cyclist chưa xác định, không đánh OK. Không coi xem box khác là đã xác nhận riêng sáu box P2 sửa hoặc tự xác nhận sửa mới của mình. |
| Một cảnh báo của script mà tôi cho là nhầm | | | |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | | | |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu:

## Exit ticket

Trả lời ba câu ở cuối báo cáo `report/team/<MSSV>_<HoTen>.md`. Báo cáo nằm trong `submit-d25` của nhóm và dùng cùng hạn nộp URL fork trên LMS.

1. Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.
2. Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.
3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?


## Cập nhật kết quả cuối trước khóa

P3 đã QC 10 box lo5, tất cả OK trên đúng mẫu seed NHOM47. Nhóm có60/60OK, tổng35 lượt T4. Các câu “chờ xuất/chưa nhận QC” phía trên là trạng thái khi ghi lượt thực hành; hiện đã nhận đủ sáu bản Save và QC. Fix log vẫn chưa xác nhận recheck độc lập từng phép sửa. Quyết định ban đầu đã duyệt: Release lo1/2/3/5, Hold lo4/6.

### Exit ticket — dự thảo để thành viên đọc và duyệt

1. Lỗi một box như E6 có thể là vật không tồn tại tại một vị trí; không suy thành L-* của cả class. Ví dụ L-SIZE Car lo4 còn133/133 ngoài khoảng H2, trung vị cạnh3,5398/1,4863/1,2741m so với đối chứng4,03815/1,73615/1,4958m. Nhóm chưa đủ mẫu xác nhận đúng giả thuyết2/3, nên giữHold thay vì khẳng định đã có lỗi cả lô hoặc tự co giãn.
2. Giữ hay hoàn tác cần đối chiếu số trước/sau, phiên bản xuất, quan sát và người khác xác minh; số box giảm hoặc cờ biến mất chưa chứng minh sửa đúng. Ví dụ phần em tham gia: lo4:170→168 box sau P3/P4, pp823 Car→Truck; QC lo4 do P2 kiểm11 mẫu đềuOK. Cảnh báo Car L-SIZE vẫn còn nên giữHold, không coi class đổi là xác nhận mọi Car nhỏ đều đúng. Nếu chỉ số xấu hơn hoặc quan sát không ủng hộ, cần giữ bản trước và xem xét hoàn tác; nhóm chưa báo đã thực hiện một lần hoàn tác nào nên không tự ghi có.
3. Nếu sau sửa chỉ còn7 box đủ điều kiện QC trong50m, xem hết7, bù mẫu lô khác nếu có để đủ60, chọnHold và ghi qc_shortfall trong diagnosis.json cùng số thực tế ở decision.md. GiữHold tới nộp theo hướng dẫn T6.

### Nội dung cá nhân còn cần bổ sung

- Một cảnh báo script em thực sự cho là nhầm, kèm frame/ID và bằng chứng; nếu chưa kiểm thì ghi chưa kiểm. Không lấy QC60/60 để tự gọi mọi cảnh báo là nhầm.
- Một quyết định em đã đổi sau khi xem, hoặc xác nhận em chưa đổi; không viết tình huống giả.
- Sau T7/T8: điều bỏ sót và vì sao giữ/đổi quyết định. Chưa nhận nội dung thực tế để điền.
