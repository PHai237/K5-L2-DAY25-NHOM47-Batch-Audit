# TK-3 · E4: một Car được người kiểm đổi thành Truck

- **Mã:** TK-3
- **Batch:** lo4
- **Mức:** chinh
- **Trạng thái:** vấn đề đã được người học báo và đối chiếu thao tác bản Save; chưa gửi Coach, chưa có Gold.
- **Kiểu:** E4, lỗi lẻ; chưa tự quy thành L-*.
- **Hiện tượng:** Một box pp823 đổi Car→Truck; bản cuối có1 Truck thay vì0 Truck ở nguồn lo4.
- **Bằng chứng:** audit_log.csv, fix_log.csv, lo<n>_fixed.json; số lượng lớp trong batch_report_sau_sua.json. Không đính kèm media.
- **Ví dụ:** lo4/s04f07/p22 nguồn/pp823; ba dòng cùng lượt P3 ghi E1/E4/E3 trong audit_log, chỉ một dòng opened=Y. JSON cuối có Truck tại cùng pp_id; không coi các dòng bổ sung là lượt mở mới.
- **Tác động:** Class và kích thước sai có thể làm lệch thống kê Car, cần tách ca Truck này khi đối chiếu L-SIZE Car.
- **Đề nghị:** Kiểm phân biệt công năng Car/Truck/Bus bằng guideline/camera, đưa ca biên vào review; không phân class chỉ bằng kích thước.
- **Đã làm:** P3 sửa class, hướng và kích thước, đã xuất bản Save; các sửa vẫn còn sau P4. QC lo4=11/11OK nhưng cảnh báo L-SIZE Car còn mở, đề xuấtHold.
