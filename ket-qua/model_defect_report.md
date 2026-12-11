# Báo cáo lỗi model · Nhóm NHOM47

## 1. Tóm tắt

Sáu lô có1092 box nguồn và1073 box trong các bản Save, giảm19 box E6 theo quan sát được ghi nhận và đối chiếu bản xuất. Nhóm còn sửa vị trí/kích thước/hướng và một ca Car thành Truck; đây là thao tác sửa tay, không phải sai số so với Gold. T4 dùng35/40 lượt, QC60/60 box trong bán kính ngang50m đều được đánh OK trên đúng phiên bản cuối. Cảnh báo số còn lại đáng chú ý là L-SIZE Car lo4 và L-Z Car/Cyclist lo6, chưa có xác nhận đúng giả thuyết theo kế hoạch; quyết định là Hold hai lô này, không tự kết luận lỗi hệ thống hoặc suy mọi cờ script là lỗi thật.

## 2. Lỗi theo class × khoảng cách × batch

Mỗi ô ghi **số box trong bản cuối / số box E6 đã xóa được người học báo**, phân khoảng theo khoảng cách ngang từ tâm nhãn, chỉ xét<=50m. Đây là số lượng nhãn và lỗi lẻ đã biết, không phải tỷ lệ chính xác của model hoặc kiểm toàn bộ vật thể. Số0 ở cột E6 nghĩa không có ca xóa đã được ghi nhận trong ô, không khẳng định ô không còn lỗi. Mẫu QC ngẫu nhiên không đại diện riêng mọi ô class×khoảng cách.

| Batch | Class | <15m | 15–30m | 30–50m | Nguồn số |
|---|---|---:|---:|---:|---|
| lo1 | Car | 29 / 0 | 55 / 0 | 56 / 1 | thống kê nhãn nguồn/bản Save; audit/fix log |
| lo1 | Cyclist | 9 / 0 | 34 / 1 | 24 / 1 | thống kê nhãn nguồn/bản Save; audit/fix log |
| lo1 | Pedestrian | 1 / 0 | 3 / 0 | 5 / 0 | thống kê nhãn nguồn/bản Save; audit/fix log |
| lo2 | Bus | 0 / 0 | 0 / 0 | 2 / 0 | thống kê nhãn nguồn/bản Save; audit/fix log |
| lo2 | Car | 17 / 0 | 17 / 0 | 27 / 0 | thống kê nhãn nguồn/bản Save; audit/fix log |
| lo2 | Cyclist | 3 / 0 | 16 / 0 | 11 / 0 | thống kê nhãn nguồn/bản Save; audit/fix log |
| lo2 | Pedestrian | 3 / 0 | 5 / 0 | 5 / 0 | thống kê nhãn nguồn/bản Save; audit/fix log |
| lo2 | Truck | 3 / 0 | 3 / 0 | 2 / 0 | thống kê nhãn nguồn/bản Save; audit/fix log |
| lo3 | Car | 31 / 0 | 42 / 1 | 63 / 1 | thống kê nhãn nguồn/bản Save; audit/fix log |
| lo3 | Cyclist | 9 / 0 | 15 / 0 | 14 / 0 | thống kê nhãn nguồn/bản Save; audit/fix log |
| lo3 | Pedestrian | 0 / 0 | 3 / 0 | 3 / 1 | thống kê nhãn nguồn/bản Save; audit/fix log |
| lo4 | Car | 27 / 0 | 50 / 1 | 56 / 0 | thống kê nhãn nguồn/bản Save; audit/fix log |
| lo4 | Cyclist | 4 / 0 | 16 / 0 | 10 / 0 | thống kê nhãn nguồn/bản Save; audit/fix log |
| lo4 | Pedestrian | 0 / 0 | 1 / 1 | 3 / 0 | thống kê nhãn nguồn/bản Save; audit/fix log |
| lo4 | Truck | 1 / 0 | 0 / 0 | 0 / 0 | thống kê nhãn nguồn/bản Save; audit/fix log |
| lo5 | Car | 29 / 0 | 35 / 1 | 56 / 2 | thống kê nhãn nguồn/bản Save; audit/fix log |
| lo5 | Cyclist | 4 / 0 | 24 / 0 | 21 / 0 | thống kê nhãn nguồn/bản Save; audit/fix log |
| lo5 | Pedestrian | 2 / 0 | 4 / 2 | 2 / 0 | thống kê nhãn nguồn/bản Save; audit/fix log |
| lo6 | Car | 31 / 1 | 50 / 1 | 44 / 1 | thống kê nhãn nguồn/bản Save; audit/fix log |
| lo6 | Cyclist | 8 / 1 | 30 / 1 | 19 / 0 | thống kê nhãn nguồn/bản Save; audit/fix log |
| lo6 | Pedestrian | 0 / 0 | 3 / 0 | 1 / 1 | thống kê nhãn nguồn/bản Save; audit/fix log |

Thay đổi class làm biến động số lượng theo class mà không xóa box: lo4 pp_id823 đổi Car→Truck, không tính thành một E6. Lo2 dùng ID CVAT dẫn xuất trong bản Save nên không lấy tập hiệu pp_id để suy xóa; nguồn và bản cuối đều145 box, biên nhận không báo xóa lo2. Bảng chi tiết có mẫu số nguồn được giữ local để đối chiếu; nhãn gốc/media không đưa lên GitHub.

## 3. Nguyên nhân gốc

| Vấn đề | Nguyên nhân cần xem xét | Bằng chứng và giới hạn |
|---|---|---|
| Box ma trên cây, hàng rào, dải cỏ | Model có thể nhầm cấu trúc tĩnh thành vật; chưa tách được ảnh hưởng cảm biến và quy trình |19 box bị xóa trên lo1/3/4/5/6; quan sát người học, không phải suy từ ít điểm. Không quy mọi box xa/ít điểm là ma. |
| Hai Cyclist ngược hướng lo3/lo4 | Hướng đầu–đuôi của model hoặc nhãn đầu vào cần kiểm | pp993 và584 được P4 báo ngược180°; bản xuất đổi yaw+174,3°/−177,2°. Không kết luận L-YAW toàn class; góc camera dùng căn hướng chưa được báo. |
| Car bị đổi thành Truck lo4 | Phân lớp theo hình dáng/kích thước có thể không đủ | pp823: P3 báo sai class và sửa; class đổi trong JSON, không tự có nhãn chuẩn để đo độ chính xác phân loại. |
| Cảnh báo sau sửa lo4/lo6 nhưng QC đềuOK | Khoảng trống xác minh đúng giả thuyết trong quy trình | Thiếu mẫu2/3 thuộc class và kiểu lỗi nghi ngờ; các lượt E6 hoặc Car không thay bằng xác nhận ground/size của class khác. Hold do chưa đủ bằng chứng, chưa tự chốt nguyên nhân vật lý. |

## 4. So với Day 24

Hai điểm yếu có dấu vết từ audit và CSV Day24 của nhóm, đã kiểm khi chuẩn bị T1/T5; không làm lại Day24:

- E8 với vật che tĩnh: L2 nguồn T có4 dòng E8 trên69 box ở s01f05/460 và s02f06/75,81,83. Snapshot T/K1 đểoccluded=0, K2 chuyển thành1. Đối chiếu Day25: người học gặp cây/hàng rào gây E6, và nhiều Cyclist khó thấy mây. Đây là hai dạng khó khăn khác nhau; không đổi E6 thành E8 hoặc ghi đã đo tự động E8. Nguồn Day24: audit_log_r1.csv, audit_parts/r1_L2.csv, CR-NHOM47-01 và guideline_v1.md.
- E4 phân biệt xe nhỏ chở khách: cùng s01f57/8428 có lịch sử Car→Truck→Bus qua T/K1/K2; nhật ký K2 nhận định là xe buýt nhỏ. Day25 lo4/s04f07/pp823 được P3 đổi Car→Truck cùng sửa hướng/kích thước. Hai ca cho thấy chỉ dựa kích thước để phân class có thể gây thêm nhầm lẫn; chưa coi cả hai nhãn cuối là Gold hoặc suy tỷ lệ lỗi toàn nhóm. Nguồn Day24: audit_log_r1.csv và ba snapshot r1_L3_T/K1/K2.

CSV v1 riêng dùng T1 s05f05 đã có provenance trong prelabel_report.md; không đồng nghĩa hoàn tất toàn bộ Day24. Ngoại lệ Coach cho bỏ đầu vào dự phòng không được tự hiểu là miễn mọi phần T1/T5.

## 5. Chưa xem / chưa đo

Không có Gold, không đo mAP, công sửa so với chuẩn hoặc tỷ lệ bỏ sót vật thật. Script không tự kiểmE4/E8, không đoE5 từ box có sẵn; E1/E7 chưa được triển khai rule đầy đủ. Không có số đo cảm biến để khẳng định giới hạn khoảng cách30m hay50m. 19 xóa là kết quả thao tác đã đối chiếu, không chứng minh các xóa đều đúng bằng kiểm độc lập. QC60 mẫu mới không thay bằng recheck từng thao tác trong fix_log. H1/H2 còn mâu thuẫn với QC và thiếu mẫu xác nhận phù hợp; không dùng đáp án Coach để điền ngược.
