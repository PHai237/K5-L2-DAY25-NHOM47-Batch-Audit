# TK-2 · E1: hai Cyclist ngược đầu–đuôi

- **Mã:** TK-2
- **Batch:** lo3,lo4
- **Mức:** nang
- **Trạng thái:** vấn đề đã được người học báo và đối chiếu thao tác bản Save; chưa gửi Coach, chưa có Gold.
- **Kiểu:** E1, lỗi lẻ; chưa tự quy thành L-*.
- **Hiện tượng:** Hai ca pp993/584 được P4 báo ngược180°; bản Save đổi yaw lần lượt+174,3° và−177,2°.
- **Bằng chứng:** audit_log.csv, fix_log.csv, lo<n>_fixed.json; số lượng lớp trong batch_report_sau_sua.json. Không đính kèm media.
- **Ví dụ:** lo3/s05f12/p28 nguồn/pp993/ServerID1236; lo4/s02f06/p7 nguồn/pp584/ServerID1282. Bản gốc so bản Save và các dòng P4 vòng3 trong audit_log.
- **Tác động:** Cyclist bị đảo hướng chuyển động dù vị trí box có vẻ phù hợp; hai ca chưa đủ kết luận L-YAW toàn class.
- **Đề nghị:** Kiểm logic phân biệt đầu–đuôi trên trường hợp tương tự, phối hợp camera/hướng cảm biến; không sửa hàng loạt bằng cộng180°.
- **Đã làm:** P4 xoay hai box và Save Job5/6, mỗi box mở lại một lần đã tính dự phòng. Chưa cung cấp camera dùng căn hướng; rechecked chưa xác nhận riêng.
