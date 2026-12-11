# Quyết định cho 6 batch · Nhóm NHOM47

Quyết định ban đầu đã được Lead duyệt: Release lo1/lo2/lo3/lo5, Hold lo4/lo6. Chưa tạo tag khóa. Quyết định áp cho sáu bản `lo<n>_fixed.json` đang dùng trong QC. Chưa có phản biện hoặc đáp án Coach để tự điền kết quả T7–T8.

Seed QC: `random.seed("NHOM47")`; rút60 box bằng `python scripts/qc_sample.py draw data --group NHOM47 --fixed ket-qua --out local/qc_draw_NHOM47_v1.csv`, sau đó đưa mẫu chưa chấm vào `ket-qua/qc.csv`. Mỗi dòng gắn fingerprint của đúng bản nhãn cuối. QC hoàn tất60/60 OK: P1=18,P2=22,P3=10,P4=10. Đây là kết quả mẫu quan sát, không chứng minh toàn bộ1073 box đều đúng. QC không tính vào35/40 lượt T4.

| Batch | Quyết định | Lỗi cả lô | Lỗi chinh trong mẫu QC | Lỗi nang | Nguyên nhân gốc | Số liệu/lý do |
|---|---|---|---:|---:|---|---|
| lo1 | Release | Chưa xác nhận lỗi cả lô | 0/10 | 0/10 | Chưa chốt nguyên nhân toàn lô | QC10/10 OK; các cảnh báo L-Z còn lại không đạt đầy đủ điều kiện số, chưa có xác nhận lỗi cả lô. Giữ các sửa lẻ đã Save. |
| lo2 | Release | Chưa xác nhận lỗi cả lô | 0/8 | 0/8 | Chưa chốt nguyên nhân toàn lô | QC8/8 OK; cảnh báo L-Z còn ở Bus chỉ có2 mẫu ground, không có đối chứng đủ điều kiện. Không kết luận lỗi hệ thống; hai Cyclist từng được căn khi mây khó rõ vẫn là giới hạn cần lưu ý. |
| lo3 | Release | Chưa xác nhận lỗi cả lô | 0/11 | 0/11 | Chưa chốt nguyên nhân toàn lô | QC11/11 OK; các xóa/sửa lẻ đã xuất, cảnh báo L-Z Pedestrian chỉ còn6 mẫu ground, không đủ kết luận cả lô. |
| lo4 | Hold | L-SIZE: cảnh báo chưa xác nhận | 0/11 | 0/11 | quy trình: thiếu xác minh đúng giả thuyết | QC11/11 OK nhưng Car vẫn có133/133 ngoài khoảng vật lý H2, trung vị cạnh3,5398/1,4863/1,2741m; chưa có mẫu xác nhận đúng class/kiểu lỗi theo2/3. Hai vòng sửa lỗi lẻ không giải quyết được mâu thuẫn này. Giữ Hold vì thiếu xác minh, không khẳng định nguyên nhân thật. |
| lo5 | Release | Chưa xác nhận lỗi cả lô | 0/10 | 0/10 | Chưa chốt nguyên nhân toàn lô | QC10/10 OK; đã xóa5 E6. Cảnh báo L-Z/L-SIZE Pedestrian chỉ có8 mẫu, chưa đủ điều kiện số/đối chứng. Hai Car vòng3 không dùng để bác bỏ L-Z Pedestrian. |
| lo6 | Hold | L-Z: cảnh báo chưa xác nhận | 0/10 | 0/10 | quy trình: thiếu xác minh đúng giả thuyết | QC10/10 OK nhưng ground lệch có dấu Car khoảng+0,526m (n114), Cyclist+0,548m (n54), chênh đối chứng khoảng0,448/0,454m; đạt điều kiện số H1 nhưng lượt soi báo E6, chưa xác nhận đúng giả thuyết độ cao. Hết6/6 lượt T4; giữ Hold vì chưa giải thích mâu thuẫn bằng chứng. |

Luật nhóm dùng: giữ thứ tự xét trong README. QC0 lỗi chỉ tạo gợi ý Release; không dùng để tự xóa cảnh báo có mẫu số lớn. Lo4/lo6 Hold vì chưa đủ bằng chứng đối chiếu/quan sát đúng giả thuyết. `root_cause=quy trình` cho hai Hold nói về thiếu xác minh trong quy trình ra quyết định, chưa khẳng định lỗi nhãn/model/cảm biến là nguyên nhân thực. `flag/type` ở hai Hold là giả thuyết còn mở, không phải chẩn đoán xác nhận. Các lô Release dùng L-NONE với nghĩa chưa xác nhận lỗi cả lô từ bằng chứng hiện tại; không coi mọi cờ là false positive.

Không sửa cả lô, bù ground, co giãn hoặc xoay hàng loạt chỉ từ thống kê. Không mở thêm T4 lo3/lo4/lo6 đã hết trần. Còn5 lượt dự phòng đúng phân bổ: lo1=2,lo2=2,lo5=1; không cần dùng hết. `rechecked` còn trống trong fix log vì chưa có đối chiếu độc lập từng phép sửa. QC là mẫu mới trên phiên bản cuối, không thay bằng xác nhận đã sửa đúng từng box.

E1/E7 chưa có rule tự động hoàn chỉnh; E4/E8 cần xem tay; E5 không đo được chỉ từ danh sách box. Các mục chưa đo giữ null trong báo cáo script, không ghi0 lỗi. QC60 box đã được người học đánh OK, không suy từ đó các vật bị bỏ sót ngoài mẫu cũng đã được kiểm.

Nguồn: README mục quyết định; audit_plan H1–H4; batch_report_sau_sua.json; qc.csv. Hạn/tag theo SUBMISSION.md, chưa tạo tag hoặc thay lịch sử để bù hạn đã qua.
