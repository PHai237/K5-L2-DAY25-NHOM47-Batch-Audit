# Báo cáo cá nhân · Day 25 · P2

- MSSV: 2A202603332
- Nhóm: NHOM47
- Phần việc thực tế: setup máy P2 giữ task lo3–lo4; vòng 2 dùng máy P1 xử lý sáu box được giao ở lo1–lo2: sửa một Car và xóa hai box ở lo1; sửa một Car và căn hai Cyclist ở lo2. Đã xác nhận Save Job89 và Job90.
- Trạng thái: đã ghi từ lời em báo sau quan sát; sáu box ban đầu của vòng 2 đã được xử lý. Hai Cyclist lo2 còn không chắc chắn vì điểm mây không rõ. Đã xuất lo1–lo2 sau Save của P2/P3 và đo các thay đổi; P3 đã xem bốn box khác nhưng còn sửa mới và box chưa rõ. QC, vòng 3 của P2 và exit ticket chưa hoàn tất. Sáu box được ghi nhận không mặc nhiên là tổng mọi lượt mở của cả nhóm.

# Phiếu cá nhân · Day 25

Điền trong lúc làm, trước khi Coach công bố đáp án ở T7: một dòng cho T1 và cho lô bạn phụ trách ở mỗi vòng T4. Sau T7, tự đối chiếu rồi viết câu cuối.

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | | | |
| Lô của tôi ở vòng 1 | | | |
| Lô của tôi ở vòng 2 | lo1: sửa một Car và xóa hai box cây bị nhận thành Cyclist. lo2: sửa chiều rộng một Car và căn hai Cyclist theo guideline; hai Cyclist còn khó xác nhận. | lo1: s03f21/p15 (pp_id393) lệch, đuôi thừa, đầu và chiều rộng thiếu; s05f39/p23 (pp_id676), s01f59/p24 (pp_id753) là box trên cây. lo2: s05f28/p4 (ServerID18187) thiếu rộng/chưa bao gương; s01f44/p6 (18102), s03f33/p6 (18155) điểm mây không rõ nên em căn theo guideline. Đã Save Job89 và Job90. | Xuất bản sau Save để đo trước/sau; nhờ P3 xác minh bản cuối trên box khác ở vòng 3. Không dùng việc căn theo guideline khi mây không rõ để tự kết luận box đúng hoặc cả lô sai kích thước. |
| Lô của tôi ở vòng 3 | | | |
| Một cảnh báo của script mà tôi cho là nhầm | | | |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | | | |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu:

## Exit ticket

Trả lời ba câu ở cuối báo cáo `report/team/<MSSV>_<HoTen>.md`. Báo cáo nằm trong `submit-d25` của nhóm và dùng cùng hạn nộp URL fork trên LMS.

1. Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.
2. Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.
3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?


## Cập nhật kết quả cuối trước khóa

P2 đã QC 22 box lo3–lo4, tất cả OK trên đúng mẫu seed NHOM47. Nhóm có60/60OK, tổng35 lượt T4. Các câu “chờ xuất/chưa nhận QC” phía trên là trạng thái khi ghi lượt thực hành; hiện đã nhận đủ sáu bản Save và QC. Fix log vẫn chưa xác nhận recheck độc lập từng phép sửa. Quyết định ban đầu đã duyệt: Release lo1/2/3/5, Hold lo4/6.

### Exit ticket — dự thảo để thành viên đọc và duyệt

1. Lỗi một box như E6 có thể là vật không tồn tại tại một vị trí; không suy thành L-* của cả class. Ví dụ L-SIZE Car lo4 còn133/133 ngoài khoảng H2, trung vị cạnh3,5398/1,4863/1,2741m so với đối chứng4,03815/1,73615/1,4958m. Nhóm chưa đủ mẫu xác nhận đúng giả thuyết2/3, nên giữHold thay vì khẳng định đã có lỗi cả lô hoặc tự co giãn.
2. Giữ hay hoàn tác cần đối chiếu số trước/sau, phiên bản xuất, quan sát và người khác xác minh; số box giảm hoặc cờ biến mất chưa chứng minh sửa đúng. Ví dụ phần em tham gia: lo1:220→217 box sau các sửa P2/P3; lo2 giữ145 box nhưng sửa hình học. QC lo1/lo2 do P1 kiểm10/8 mẫu đềuOK; Cyclist18186 vẫn là ca chưa rõ từ vòng3, không suy mẫu QC đã kiểm đúng box đó. Nếu chỉ số xấu hơn hoặc quan sát không ủng hộ, cần giữ bản trước và xem xét hoàn tác; nhóm chưa báo đã thực hiện một lần hoàn tác nào nên không tự ghi có.
3. Nếu sau sửa chỉ còn7 box đủ điều kiện QC trong50m, xem hết7, bù mẫu lô khác nếu có để đủ60, chọnHold và ghi qc_shortfall trong diagnosis.json cùng số thực tế ở decision.md. GiữHold tới nộp theo hướng dẫn T6.

### Nội dung cá nhân còn cần bổ sung

- Một cảnh báo script em thực sự cho là nhầm, kèm frame/ID và bằng chứng; nếu chưa kiểm thì ghi chưa kiểm. Không lấy QC60/60 để tự gọi mọi cảnh báo là nhầm.
- Một quyết định em đã đổi sau khi xem, hoặc xác nhận em chưa đổi; không viết tình huống giả.
- Sau T7/T8: điều bỏ sót và vì sao giữ/đổi quyết định. Chưa nhận nội dung thực tế để điền.
