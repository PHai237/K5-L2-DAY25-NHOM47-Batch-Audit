# Báo cáo nhóm · Day 25 · NHOM47 · L2

Phân công và MSSV thật ở [TEAM.md](../../TEAM.md). Nhóm giữ task gốc theo máy: Hải lo1/2; Dương lo3/4; Hùng lo5; Hạ lo6. Các vòng đổi người theo bảng nhóm4, không chuyển task hoặc mở cả sáu task trên một máy. Máy Hải tổng hợp nhãn số đủ sáu lô.

## Kết quả T1–T6

- T1: frame riêng s05f05, Task102/Job91, prelabel30→bảnSave15; công quy ước6,5, vẽ từ đầu15, tiết kiệm khoảng56,7%. Không phải thời gian đo thực tế hoặc độ chính xác. Tham chiếu Day24v1 riêng có provenance; câu checks.py bắt đúng/bỏ sót vẫn cần quan sát có ID, không tự điền.
- T2: kế hoạch đã push nhưng muộn mốc15:00 (ghi nhận16:46 ngày11/12/2026). Coach cho tiếp tục và AI hỗ trợ T3 đã được xác nhận; không thay thời điểm Git để thành đúng hạn.
- T3: H1ground có dấu/tuyệt đối, H2hai nhánh cảnh báo, H3tâm chỉ thăm dò, H4hướng; seed/mẫu/ngưỡng theo audit_plan. Code và rule được kiểm bằng7 test plan +5 test tools. E4/E5/E8 không ghi0 khi chưa kiểm.
- T4:35/40 lượt, đủ sáu bản xuất cuối; nguồn1092→Save1073box (19xóaE6), còn các sửa lẻ hướng/vị trí/class/kích thước. Không có sửa tham số cả lô từ suy đoán. Nhiều dòng mã lỗi/đổi thao tác không mặc nhiên là thêm lượt mở.
- T5: báo cáo class×khoảng cách×lô và3ticketE6/E1/E4; hai điểm yếu Day24 là occlusion vật che tĩnh và phân lớp xe nhỏ. Không có mAP/Gold hoặc công sửa so với đáp án.
- T6: seedNHOM47;60/60boxOK, mỗi lô>=8; hash mẫu khớp đúng sáu bản Save. Quyết định đề xuất giữHoldlo4/lo6 vì mâu thuẫn cảnh báo số/QC chưa được giải thích đúng giả thuyết; các lô khác Release.

| Lô | Box nguồn→Save | Lượt T4 | QC OK/mẫu | Quyết định | Cảnh báo cần lưu ý |
|---|---:|---:|---:|---|---|
| lo1 | 220→217 | 5 | 10/10 | Release | QC10/10 OK; các cảnh báo L-Z còn lại không đạt đầy đủ điều kiện số, chưa có xác nhận lỗi cả lô. Giữ các sửa lẻ đã Save. |
| lo2 | 145→145 | 5 | 8/8 | Release | QC8/8 OK; cảnh báo L-Z còn ở Bus chỉ có2 mẫu ground, không có đối chứng đủ điều kiện. Không kết luận lỗi hệ thống; hai Cyclist từng được căn khi mây khó rõ vẫn là giới hạn cần lưu ý. |
| lo3 | 183→180 | 7 | 11/11 | Release | QC11/11 OK; các xóa/sửa lẻ đã xuất, cảnh báo L-Z Pedestrian chỉ còn6 mẫu ground, không đủ kết luận cả lô. |
| lo4 | 170→168 | 7 | 11/11 | Hold | QC11/11 OK nhưng Car vẫn có133/133 ngoài khoảng vật lý H2, trung vị cạnh3,5398/1,4863/1,2741m; chưa có mẫu xác nhận đúng class/kiểu lỗi theo2/3. Hai vòng sửa lỗi lẻ không giải quyết được mâu thuẫn này. Giữ Hold vì thiếu xác minh, không khẳng định nguyên nhân thật. |
| lo5 | 182→177 | 5 | 10/10 | Release | QC10/10 OK; đã xóa5 E6. Cảnh báo L-Z/L-SIZE Pedestrian chỉ có8 mẫu, chưa đủ điều kiện số/đối chứng. Hai Car vòng3 không dùng để bác bỏ L-Z Pedestrian. |
| lo6 | 192→186 | 6 | 10/10 | Hold | QC10/10 OK nhưng ground lệch có dấu Car khoảng+0,526m (n114), Cyclist+0,548m (n54), chênh đối chứng khoảng0,448/0,454m; đạt điều kiện số H1 nhưng lượt soi báo E6, chưa xác nhận đúng giả thuyết độ cao. Hết6/6 lượt T4; giữ Hold vì chưa giải thích mâu thuẫn bằng chứng. |

## Giới hạn và phần cần người học hoàn tất

Không tìm đáp án hoặc lỗi Coach cài vào lô. Các cờ thăm dò không phải nhãn lỗi; 60boxQCOK không chứng minh toàn bộ dữ liệu đúng hoặc mọi phép sửa được recheck độc lập. Quyết định ở decision/diagnosis đã được Lead duyệt; không tự tạo thời gian hay bằng chứng quan sát camera cho từng box.

T7–T8: chưa nhận nội dung phản biện/đáp án, chưa có kết luận sau công bố. Slide4 giữ mục chưa nhận thông tin; không viết điều bỏ sót giả hoặc tự tạo verdict_revised.json. Đã nhận báo cáo/exit ticket được duyệt của P1–P4; các nhận xét chưa có bằng chứng riêng được giữ rõ, không tự bổ sung. T1 đã ghép pp13/p14 có cờ và pp12/p13 không cờ với các quyết định xóa đã xác nhận; chưa coi mãE8 là nguyên nhân đã kiểm đúng.

Checker MSSV chỉ nhận chữ số trong khi nhóm có MSSV2A...: giữ đúng MSSV, không sửa checker Student để lách. Theo hướng dẫn Coach được người học chuyển lại: MSSV ghi theo định dạng hiện có, Coach sẽ có cách kiểm riêng. Giữ nguyên MSSV thật2A..., không sửa checker hoặc rút gọn ID để làm lệnh báo đạt. Lệnh lock/submit của bản Student vẫn có thể dừng vì regex số; đây là giới hạn tương thích đã ghi, không giả báo pass. Chưa tạo lock-d25/submit-d25, chưa nộp URL LMS thay thành viên. Hồ sơ Git hoàn thành không đồng nghĩa đã nộp LMS hoặc đúng hạn lớp.

## Bằng chứng

[Kế hoạch](../../ket-qua/audit_plan.md), [T1](../../ket-qua/prelabel_report.md), [báo cáo script](../../ket-qua/batch_report_sau_sua.json), [audit](../../ket-qua/audit_log.csv), [fix](../../ket-qua/fix_log.csv), [QC](../../ket-qua/qc.csv), [quyết định](../../ket-qua/decision.md), [T5](../../ket-qua/model_defect_report.md), [ticket](../../ket-qua/tickets/).

Phần chuẩn bị T7–T8 và kịch bản trình bày/phản biện nằm trong [t7_t8.md](t7_t8.md). Kịch bản không phải biên bản buổi phản biện đã diễn ra; chưa tạo verdict_revised.json khi chưa có thay đổi thực tế.
