# Báo cáo cá nhân · Day 25 · P2

- MSSV: 2A202603332
- Nhóm: NHOM47
- Phần việc thực tế:
  - Setup máy P2, giữ task lo3 (Task 5/Job 5) và lo4 (Task 6/Job 6).
  - Vòng 1: đọc báo cáo script của lo3–lo4.
  - Vòng 2: dùng máy P1 để xử lý sáu box được giao ở lo1–lo2. Ở lo1, sửa một Car và xóa hai box. Ở lo2, sửa một Car và căn lại hai Cyclist. Đã xác nhận Save Job89 và Job90.
  - Vòng 3: dùng máy P4 (Job27) để xóa hai box ma ở lo6, mỗi box một lượt.
  - T6: QC 22 box lo3–lo4.
- Trạng thái: nội dung ghi theo lời em báo sau khi quan sát, và đã đối chiếu với `ket-qua/audit_log.csv`, `fix_log.csv`, `qc.csv`.
  - T7–T8: chưa thực hiện.
  - Sáu box vòng 2 và hai box vòng 3 là lượt của riêng P2, không phải tổng số lượt mở của cả nhóm.

# Phiếu cá nhân · Day 25

Điền trong lúc làm, trước khi Coach công bố đáp án ở T7: một dòng cho T1 và cho lô bạn phụ trách ở mỗi vòng T4. Sau T7, tự đối chiếu rồi viết câu cuối.

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Không tham gia T1. | | |
| Lô của tôi ở vòng 1 | lo3–lo4. Script cảnh báo lo4 Car L-SIZE, đạt điều kiện số ở nhánh B. lo4 Cyclist có cảnh báo L-Z, nhưng chỉ ở mức thăm dò. lo3 Pedestrian có cảnh báo L-Z nhưng thiếu mẫu. Cả ba chưa phải lỗi đã xác nhận. | lo4 Car: 135 box ở 6 frame, 100% nằm ngoài Bảng 4.3. Trung vị 3,54 × 1,49 × 1,27 m, cả ba cạnh dưới cận dưới 3,8 / 1,7 / 1,4 m. lo4 Cyclist: đáy −1,14 m, lệch tham chiếu +0,42 m, nhưng delta_ground có dấu chỉ +0,21 m (< 0,30). lo3 Pedestrian: chỉ có 7 box ở 4 frame. | Vòng 2 do P3 mở box: kiểm Car lo4 có ôm vật không, và đáy Cyclist lo4 có nổi lên không. Chưa đủ box xác nhận thì giữ chưa kết luận. |
| Lô của tôi ở vòng 2 | lo1: sửa một Car và xóa hai box cây bị nhận thành Cyclist. lo2: sửa chiều rộng một Car và căn hai Cyclist theo guideline. | lo1: s03f21/p15 (pp_id 393) lệch, đuôi thừa, đầu và chiều rộng thiếu; s05f39/p23 (pp_id 676) và s01f59/p24 (pp_id 753) là box trên cây. lo2: s05f28/p4 (ServerID 18187) thiếu chiều rộng, chưa bao gương; s01f44/p6 (18102) và s03f33/p6 (18155) có điểm mây không rõ nên em căn theo guideline. Đã Save Job89 và Job90. | Xuất bản sau Save để đo trước/sau; nhờ P3 xác minh bản cuối trên box khác ở vòng 3. Không dùng việc căn theo guideline khi điểm mây không rõ để tự kết luận box đúng hay cả lô sai kích thước. |
| Lô của tôi ở vòng 3 | lo6: xóa hai box ma (E6, mức chinh), mỗi box một lượt. | s05f41/p13 Car (pp_id 811) và s01f56/p36 Pedestrian (pp_id 666) là box nhiễu, không có vật. Đã xóa thủ công trên CVAT Job27 (máy P4) và Save. | Lead đối chiếu bản Save của lo6. QC T6 xem trên bản cuối. |
| Một cảnh báo của script mà tôi cho là nhầm | Không có. | | |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | Không có. | | |

QC T6: đã xem 22 box lo3–lo4 theo mẫu có seed (11 box lo3, 11 box lo4). Cả 22 box đều `OK`, không có box nào ghi `level` (`ket-qua/qc.csv`, reviewer P2).

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: không có.

T7–T8: chưa thực hiện.

## Exit ticket

1. **Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.**

   Lỗi một box chỉ nằm ở một box riêng lẻ. Ví dụ, ở lo1, box pp_id 676 là cây bị gán Cyclist (E6). Lỗi cả lô thì lặp lại trên cả một class. Ví dụ, L-SIZE ở lo4 Car: 135/135 box nằm ngoài Bảng 4.3. Trung vị là 3,54 × 1,49 × 1,27 m, nhỏ hơn trung vị các lô đối chứng 12,3% / 14,4% / 14,8%. Người khác có thể xác minh bằng mục lo4, L-SIZE, Car trong `ket-qua/batch_report.json`.

2. **Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**

   Ở lo1 Cyclist, sau khi tôi xóa hai box trên cây (pp_id 676, 753):
   - trung vị |delta_ground| giảm từ 0,416 m xuống 0,321 m;
   - trung vị delta_ground có dấu giảm từ +0,209 m xuống +0,197 m;
   - n giảm từ 69 xuống 67.

   Số liệu lấy từ `batch_report.json` và `batch_report_sau_sua.json`. Chỉ số không xấu đi nên giữ phép sửa. Sau đó, P3 xác minh bản cuối trên các box khác của lo1 ở vòng 3. lo1 vẫn còn cảnh báo L-Z sau sửa, nên đây chưa phải bằng chứng lô đã hết lỗi.

3. **Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**

   Chọn Hold. Xem hết 7 box, ghi `qc_shortfall` trong `ket-qua/diagnosis.json` (ví dụ "Còn 7 box trong bán kính 50 m sau sửa") và ghi lý do trong `ket-qua/decision.md`. Giữ Hold đến lúc nộp.
