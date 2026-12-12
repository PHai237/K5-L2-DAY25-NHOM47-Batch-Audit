# Báo cáo cá nhân · Day 25 · P3

- MSSV: 2A202603353
- Nhóm: NHOM47
- Trạng thái duyệt: Hùng/P3 đã đọc và xác nhận báo cáo.
- Phần việc: vòng 2 kiểm lo3–lo4 trên máy Dương; vòng 3 kiểm lo1–lo2 trên máy P1; QC 10 box lo5, cả 10 đều OK theo `ket-qua/qc.csv`.
- Trạng thái: đã lưu và xuất lo1–lo2 sau sửa; đã nhận bản xuất v2 lo3–lo4 và đối chiếu hash theo ghi nhận trước đó. QC ở đây là 10 box lo5, không đại diện QC T6 tối thiểu 60 box cho cả nhóm. ServerID18186 ở lo2 vẫn chưa xác định vì điểm mây không rõ. Chưa có ghi nhận kết quả T7–T8.

## Nhật ký phần việc

| Phần | Kết luận và dấu hiệu | Trạng thái / việc còn lại |
| --- | --- | --- |
| Vòng 1 · lo5–lo6 | Repo chưa có nhật ký phần việc vòng 1 của P3. | Chưa có thông tin thực tế để điền. |
| Vòng 2 · lo3–lo4, trên máy Dương | lo3: xóa pp_id473 và 544; sửa hướng pp_id472. lo4: xóa pp_id828; giữ pp_id949; pp_id823 sửa hướng, đổi class Car→Truck và chỉnh kích thước. | `audit_log.csv` ghi P3 là reviewer và các thao tác tương ứng; bản xuất v2 đối chiếu với nguồn, không phải Gold/QC độc lập. |
| Vòng 3 · lo1–lo2 | lo1: sửa Car pp_id565 tại s03f21/p23, xóa pp_id171 tại s01f29/p5. lo2: chỉnh nhẹ Car ServerID18208 tại s05f28/p25; giữ nguyên Cyclist ServerID18186 tại s05f28/p3 vì điểm mây không rõ. | `fix_log.csv` xác nhận thao tác Save và số đo thay đổi. Các thay đổi pp_id393, pp_id676/753, ServerID18187/18102/18155 thuộc P2 theo nhật ký, không tính là thao tác P3. Sửa mới của P3 chưa có xác minh độc lập; 18186 để chưa xác định, không đánh OK. |
| QC lo5 | `ket-qua/qc.csv` có 10 dòng lo5, reviewer P3; cả 10 là `OK`. | Kết quả QC cục bộ lo5; không thay thế tiêu chí QC nhóm T6 (ít nhất 60 box, ít nhất 8 mỗi lô). |

## Nhận xét cá nhân

| Mục | Ghi nhận hiện có |
| --- | --- |
| Cảnh báo script đã kiểm và thấy nhầm | Chưa có cảnh báo nào được ghi nhận là P3 đã kiểm và xác nhận nhầm. Ghi chú script nói các cảnh báo cần kiểm không tự động được coi là false positive; không tự gán một ví dụ. |
| Box ban đầu định giữ nhưng xem kỹ phải sửa / quyết định đã đổi | Repo không ghi nhận box nào P3 ban đầu định giữ rồi đổi sang sửa, cũng không ghi nhận quyết định nào P3 đã đổi. Ý định ban đầu chưa được ghi nên không thể kết luận là không có. |
| T7–T8 | Chưa thực hiện. |

## Exit ticket

1. **Lỗi cả lô và lỗi một box:** lỗi cả lô là mẫu sai lặp trên nhiều box cùng lô/class; lỗi một box cần xác nhận riêng và không đủ để kết luận toàn lô. Ví dụ cảnh báo `L-SIZE` ở lo4: 135 box Car có 100% kích thước ngoài khoảng; trung vị dài/rộng/cao là 3,5398/1,4863/1,2741 m. Đây là bằng chứng sàng lọc theo lô trong `ket-qua/script_note.md`, cần phân biệt với kết luận xác nhận từng box.
2. **Giữ hay hoàn tác phép sửa:** với pp_id565 ở s03f21/p23, `fix_log.csv` ghi tâm box đổi từ (-26,0612; 36,9883) m sang (-26,3322; 37,3057) m, độ dịch 0,4173 m. Đây là độ thay đổi giữa nhãn nguồn và bản đã Save, không phải sai số so với nhãn chuẩn. Nhật ký không ghi box độc lập nào P3 đã dùng để xác minh kết quả, nên bằng chứng hiện có chưa đủ để khẳng định giữ hay hoàn tác; cần đối chiếu độ khít với điểm mây và kiểm một box khác cùng kiểu trước khi kết luận.
3. **Nếu sau sửa chỉ còn 7 box đủ điều kiện QC:** chọn **Hold**, ghi `qc_shortfall` trong `diagnosis.json` và giữ Hold đến lúc nộp, theo hướng dẫn T6.

## Mục còn thiếu

- Bổ sung kết quả xác minh độc lập trên box khác nếu P3 thực sự đã làm; nếu chưa, giữ rõ trạng thái chưa xác minh.
- T7–T8 chưa thực hiện; không có kết luận sau công bố đáp án/phản biện để bổ sung.
