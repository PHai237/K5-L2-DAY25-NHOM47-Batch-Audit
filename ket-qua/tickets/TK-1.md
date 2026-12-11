# TK-1 · E6: model nhận cấu trúc tĩnh thành vật thể

- **Mã:** TK-1
- **Batch:** lo1,lo3,lo4,lo5,lo6
- **Mức:** chinh: theo các ca đã ghi mức trong audit; không áp cho mọi ca chưa báo mức
- **Trạng thái:** vấn đề đã được người học báo và đối chiếu thao tác bản Save; chưa gửi Coach, chưa có Gold.
- **Kiểu:** E6, lỗi lẻ; chưa tự quy thành L-*.
- **Hiện tượng:** 19 box xóa từ1092 xuống1073 trên sáu bản Save; không phải19 lượt soi duy nhất hoặc tỷ lệ lỗi toàn bộ model.
- **Bằng chứng:** audit_log.csv, fix_log.csv, lo<n>_fixed.json; số lượng lớp trong batch_report_sau_sua.json. Không đính kèm media.
- **Ví dụ:** lo1/s05f39/pp676: P2 thấy cây; lo3/s03f14/pp920: P4 không thấy vật; lo6/s01f43/pp780: hàng rào. Box nguồn có ID cụ thể trong audit_log, danh sách xóa trong fix_log.
- **Tác động:** Class Car/Cyclist/Pedestrian; nếu giữ box ma sẽ tạo vật thể không có thật. Không dùng khoảng cách xa/ít điểm làm điều kiện tự xóa.
- **Đề nghị:** Đội model kiểm lại hard negative cây/hàng rào/dải phân cách và đánh giá theo khoảng cách; cần tập kiểm độc lập trước thay đổi model.
- **Đã làm:** Đã xóa đúng19 box trong sáu bản Save; QC60 box còn lại đềuOK. Chưa có Gold hoặc recheck độc lập từng xóa.
