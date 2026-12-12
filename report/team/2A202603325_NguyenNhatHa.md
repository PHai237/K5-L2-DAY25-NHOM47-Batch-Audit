# Báo cáo cá nhân · Day 25 · P4

- MSSV: 2A202603325
- Nhóm: NHOM47
- Phần việc thực tế:
  - Setup máy P4, giữ task gốc `lo6` (`D25-NHOM47-lo6`, Task 26 / Job 27).
  - Vòng 1: đọc báo cáo script của `lo6` (chưa mở box).
  - Vòng 2: trên máy P3 (Hùng, Job 44) xử lý `lo5`, xóa 3 box ma (`E6`): `pp_id 407` (`Car`), `pp_id 124` và `pp_id 885` (`Pedestrian`), đã Save Job 44. Mỗi box xem liên tục một lượt; tổng **3 lượt**, không phải 9.
  - Vòng 3: trên máy P2 (Dương, Task 5/Job 5 cho `lo3` và Task 6/Job 6 cho `lo4`), xác minh 4 box (phát hiện 2 `E6` và 2 `E1`), sau đó theo giao việc Lead mở lại mỗi box một lần để sửa và đã Save cả hai job: xóa `pp_id 920` (`lo3`) và `pp_id 677` (`lo4`); xoay `pp_id 993` (`lo3`, `+174,3°`) và `pp_id 584` (`lo4`, `-177,2°`). Tổng **8 lượt** gồm 4 lượt xác minh và 4 lượt mở lại sửa.
  - T6: QC **10 box `lo6`** theo mẫu có seed `NHOM47`, tất cả **10/10 `OK`** (`ket-qua/qc.csv`, reviewer `P4`).
- Trạng thái:
  - Nội dung đã được P4 duyệt theo quan sát thực tế và đối chiếu với `ket-qua/audit_log.csv`, `fix_log.csv`, `batch_report.json`, `batch_report_sau_sua.json`, `qc.csv`.
  - Camera/view cụ thể dùng khi căn hướng `pp_id 993` (`lo3`) và `pp_id 584` (`lo4`): **chưa xác định** (không nhớ rõ; không mở lại CVAT để tạo bằng chứng).
  - 3 lượt vòng 2 (`lo5`) và 8 lượt vòng 3 (`lo3–lo4`) là lượt mở của riêng P4, không phải tổng số lượt mở của cả nhóm.
  - T7–T8: **chưa thực hiện**.

# Phiếu cá nhân · Day 25

Điền trong lúc làm, trước khi Coach công bố đáp án ở T7: một dòng cho T1 và cho lô bạn phụ trách ở mỗi vòng T4. Sau T7, tự đối chiếu rồi viết câu cuối.

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Không tham gia trực tiếp T1 (T1 thực hiện trên frame Day 24 `s05f05` theo `ket-qua/prelabel_report.md`). | | |
| Lô của tôi ở vòng 1 | `lo6`: đọc báo cáo script. Script cảnh báo thăm dò `L-Z` đạt điều kiện số trên `Car` và `Cyclist`; `Pedestrian` có cảnh báo `L-Z` và `L-SIZE` nhưng thiếu mẫu (`n=5`). Chưa mở box, chưa kết luận lỗi khi chưa có xác minh quan sát. | `lo6 Car`: 128 box trên 6 frame (117 box có ground hợp lệ), trung vị đáy −1,230 m, `median_delta_ground` +0,518 m, lệch các lô đối chứng 0,439 m. `lo6 Cyclist`: 59 box trên 5 frame (56 box có ground hợp lệ), trung vị đáy −0,890 m, `median_delta_ground` +0,555 m, lệch các lô đối chứng 0,439 m. `lo6 Pedestrian`: 5 box trên 4 frame. | Chuyển sang vòng 2 (P1) và vòng 3 (P2) mở box kiểm chứng trên CVAT Job 27. |
| Lô của tôi ở vòng 2 | `lo5`: đã xóa `pp_id 407` (`Car`), `pp_id 124` và `pp_id 885` (`Pedestrian`), đã Save Job 44 trên máy P3. Tổng **3 lượt** mở (mỗi box xem liên tục một lượt, không phải 9). | Không thấy vật thật trên camera, điểm mây tại vị trí là hàng rào hoặc bụi cây; mã `E6` (box ma). Bản nhãn sau xóa giảm 3 box so với nguồn 182 (còn 179 box sau sửa vòng 2). | Sáu dòng thao tác bổ sung đã đính chính `opened=N` để giữ đúng 3 lượt mở thực tế. Chuyển vòng 3 (P1) xác minh trên box khác và đo lại bằng `batch_checks.py`. |
| Lô của tôi ở vòng 3 | `lo3–lo4`: ban đầu xác minh thấy 2 `E6` và 2 `E1`; sau đó mở lại mỗi box một lần để sửa theo giao việc Lead, đã Save Job 5 và Job 6. Tổng **8 lượt** (4 lượt xác minh + 4 lượt mở lại sửa), hết dự phòng cả hai lô (`7/7` mỗi lô). | `lo3`: xóa `s03f14/p18` (`pp_id 920`/1142), xoay `s05f12/p28` (`pp_id 993`/1236, độ đổi yaw +174,3°). `lo4`: xoay `s02f06/p7` (`pp_id 584`/1282, độ đổi yaw −177,2°), xóa `s03f52/p37` (`pp_id 677`/1372). Các dòng quan sát ban đầu `fixed=N` vẫn giữ trong nhật ký làm lịch sử. | Camera/view cụ thể dùng khi căn hướng `993`/`584`: **chưa xác định** (không nhớ, không mở lại CVAT). Bản v2 (`lo3_fixed.json` 180 box, `lo4_fixed.json` 168 box) đã khớp SHA256 tại P1; không mở thêm trong trần T4 đã hết. |
| Một cảnh báo của script mà tôi cho là nhầm | Không có. | | |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | Không có. | | |

QC T6: đã chấm **10 box `lo6`** theo mẫu có seed `NHOM47`. Cả **10/10 box đều `OK`**, không có box nào ghi `level` (`ket-qua/qc.csv`, reviewer `P4`).

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: Không có (chưa đối chiếu T7).

T7–T8: Chưa thực hiện.

## Exit ticket

Trả lời ba câu ở cuối báo cáo `report/team/<MSSV>_<HoTen>.md`. Báo cáo nằm trong `submit-d25` của nhóm và dùng cùng hạn nộp URL fork trên LMS.

1. **Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.**

   Lỗi một box là sai sót đơn lẻ trên một đối tượng riêng biệt, ví dụ `pp_id 407` (`Car`) ở `lo5` là box ma (`E6`) không có vật thật. Lỗi cả lô là sai lệch lặp lại có hệ thống trên cả một class trong lô. Ví dụ dấu hiệu **`L-Z`** ở **`lo6 Car`**: có `128` box trên `6` frame (`117` box có ground hợp lệ), trung vị đáy là `−1,230 m`, trung vị `delta_ground` có dấu là `+0,518 m` (trung vị tuyệt đối `0,526 m`) và lệch so với trung vị các lô đối chứng `0,439 m`. Người khác có thể xác minh trực tiếp tại mục `lo6`, `L-Z`, `Car` trong `ket-qua/batch_report.json`.

2. **Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**

   Quyết định giữ hay hoàn tác dựa trên việc chạy lại `batch_checks.py` để so chỉ số trước và sau sửa (tốt lên hoặc không xấu đi thì giữ; xấu đi thì hoàn tác) kết hợp xác minh bằng mắt trên các box khác. Ví dụ ở **`lo5 Pedestrian`** (so sánh `ket-qua/batch_report.json` và `ket-qua/batch_report_sau_sua.json` sau khi xóa các box ma):
   - `n` giảm từ `10` xuống `8`;
   - trung vị `delta_ground` có dấu giảm từ `+0,494 m` xuống `+0,217 m`;
   - trung vị `|delta_ground|` giảm từ `0,498 m` xuống `0,451 m`;
   - tỉ lệ ngoài Bảng 4.3 giảm từ `0,800` xuống `0,750`.

   Chỉ số không xấu đi nên giữ phép sửa. Tuy nhiên, cần người khác mở ít nhất 2 box khác (không trùng box đã sửa) ở vòng sau và QC độc lập ở T6 để xác minh (vì `lo5 Pedestrian` còn `n = 8 < 10`, vẫn giữ giới hạn thiếu mẫu và cảnh báo thăm dò, chưa coi là bằng chứng lô đã hết lỗi).

3. **Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**

   Chọn **Hold** và giữ `Hold` đến lúc nộp. Nhóm vẫn xem hết cả 7 box đủ điều kiện, ghi lý do thiếu mẫu vào trường `qc_shortfall` trong `ket-qua/diagnosis.json` (ví dụ `"Còn 7 box trong bán kính 50 m sau sửa"`) và ghi rõ số lượng thực tế cùng lý do trong `ket-qua/decision.md`.
