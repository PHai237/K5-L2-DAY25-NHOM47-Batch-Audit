# Ghi chú script · Nhóm NHOM47

1. Quy tắc đo cả batch bắt được gì, với ngưỡng nào:

Lead xác nhận Coach cho tiếp tục sau push muộn và cho AI hỗ trợ T3; ghi nhận ở phần thay đổi của kế hoạch. Script chỉ đọc dữ liệu local, không mở CVAT, sửa annotation hoặc tự xác nhận lỗi. Phạm vi là tâm box trong bán kính ngang ≤50 m. Các lô đối chứng là những lô khác cùng class có ≥10 mẫu hợp lệ ở ≥2 frame; lấy trung vị của các trung vị từng lô, mỗi lô trọng số bằng nhau, cần ít nhất 2 lô đối chứng.

- L-Z: báo trung vị đáy, độ lệch tham chiếu, trung vị delta_ground có dấu, trung vị trị tuyệt đối, số ground hợp lệ/thiếu và số frame hợp lệ. Thăm dò khi lệch tham chiếu >0,25 m hoặc abs(trung vị có dấu)/trung vị tuyệt đối >0,30 m. Điều kiện số đầy đủ còn cần ≥10 ground hợp lệ/≥2 frame, lệch tham chiếu >0,25 m, abs(trung vị có dấu)>0,30 m và chênh trung vị delta_ground với đối chứng >0,20 m. Ground thiếu không thay bằng 0.
- L-SIZE: nhánh A là một cạnh trung vị chênh đối chứng >15%, kể cả vẫn trong Bảng 4.3; HOẶC nhánh B là >50% box ngoài khoảng và có cạnh trung vị ngoài khoảng. Không dùng điều kiện AND giữa hai nhánh. Cần đối chiếu LiDAR/quan sát trước kết luận. Ô thiếu mẫu/đối chứng chỉ giữ thăm dò.
- L-XY: ít nhất 12 điểm trong mỗi box; ≥10 box hợp lệ/≥2 frame; vector trung vị (tâm box trừ trung bình điểm nhìn thấy) dài >0,30 m, ≥70% cùng hướng và khác vector đối chứng >0,20 m. Không có đối chứng chỉ có thể giữ dấu hiệu local thăm dò. Vector không phải tham số dịch sửa; bề mặt nhìn thấy, hướng cảm biến và che khuất có thể gây lệch.
- L-YAW: Cyclist ghép Car gần nhất cùng frame trong 8 m, yaw chênh >135° tính theo góc vòng tròn. Cần ≥10 cặp/≥2 frame; tỷ lệ ngược >50% và cao hơn trung vị đối chứng >30 điểm phần trăm. Thiếu đối chứng giữ giới hạn thăm dò; kết luận vẫn phải xác nhận hướng ít nhất hai box bằng camera.

Lệnh đã chạy:

```powershell
.venv\Scripts\python.exe -X utf8 src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv --review-details local/t3_review_details.json
```

Kết quả: 6 lô, 1060 box sau lọc phạm vi, 516 dòng cờ (E2: 400, E3: 66, E6: 50). Một box có thể nhận nhiều cờ, nên 516 không phải số box sai. `batch_report.json` giữ số đo class × lô, các giả thuyết kể cả không phát cờ, số mẫu/đối chứng và trạng thái xác nhận người học còn chờ. Cờ cả lô hiện có:

| Lô | Cảnh báo thăm dò | Giới hạn/ưu tiên xác minh |
|---|---|---|
| lo1 | L-Z | Cyclist lệch tham chiếu nhưng delta_ground có dấu chưa đạt; Pedestrian thiếu mẫu. |
| lo2 | L-Z, L-SIZE | Bus chỉ còn 2 box trong phạm vi, không có đối chứng; Cyclist có cạnh cao trung vị lệch đối chứng khoảng 15,81%, cần xem hình dạng/độ khít. |
| lo3 | L-Z | Pedestrian chỉ có 7 box, ground gần tham chiếu local; không đủ kết luận lỗi cả lô. |
| lo4 | L-Z, L-SIZE | Car 135 box: trung vị dài/rộng/cao 3,5398/1,4863/1,2741 m; 100% ngoài Bảng 4.3, nhánh B phát cờ. Chưa kết luận hệ số sửa. |
| lo5 | L-Z, L-SIZE | Pedestrian 10 box nhưng không đủ hai lô đối chứng hợp lệ; giữ thăm dò. |
| lo6 | L-Z, L-SIZE | Car có 117 ground hợp lệ, median delta_ground +0,51785 m; Cyclist 56 ground hợp lệ, +0,55467 m. Đạt tiêu chí số H1 ở hai class này; còn cần quan sát. Pedestrian chỉ 5 box. |

Chưa có ô đạt cờ L-XY/L-YAW theo ngưỡng hiện tại. Tỷ lệ yaw >135° của Cyclist ở lo1–lo6 lần lượt 9/35, 0/3, 7/17, 3/15, 3/23, 10/27; riêng lo2 thiếu cặp. Không phát cờ không chứng minh không có lỗi hướng/tâm. Không sửa ngưỡng để làm xuất hiện cờ.

Trạng thái mã box:

| Mã | Đã kiểm gì | Cách ghi |
|---|---|---|
| E2 | abs(đáy−ground)>0,30 m trên ground hợp lệ | Tử/mẫu riêng, số ground thiếu; không coi cờ là lỗi thật. |
| E3 | Cạnh ngoài Bảng 4.3 đã nới 15% theo rule_size starter | Khác tỷ lệ ngoài khoảng vật lý không nới của H2; báo riêng. |
| E6 | Có <5 điểm trong hộp | Chỉ nghi ít điểm; vật thật xa/che khuất cũng có thể nhận cờ. |
| E1, E7 | Chưa triển khai rule box xác nhận | null/chưa kiểm; H4/H3 chỉ là chỉ số theo lô. |
| E4, E8 | Chưa có phép đo tự động xác nhận class/occlusion | null, cần người học xem. |
| E5 | Không thể xác nhận vật thiếu chỉ từ danh sách box | null, cần quét frame bằng quan sát. |

2. Cảnh báo nhầm đã thấy (batch nào, vì sao):

Tại lần đo T3 ban đầu chưa có lượt quan sát Day25 được ghi nhận để xác nhận cảnh báo nhầm; xem cập nhật bản xuất ở cuối tệp cho trạng thái sau thao tác P2/P3. Các cảnh báo lo1/lo3 từ tham chiếu độ cao và ô Pedestrian thiếu mẫu là trường hợp cần kiểm, không tự ghi thành false positive. Tham chiếu độ cao không thay cho mặt đất local; kích thước khác có thể do loại xe/model; ít điểm không chứng minh box ma. Không tìm lỗi Coach cài hoặc Gold để hiệu chỉnh script.

3. Thứ script không bắt được và cách nhóm bù bằng cách mở box:

E4/E5/E8 và hướng/độ khít thật còn cần người học xác minh. Ground dùng percentile vòng lân cận nên có thể bị địa hình/vật che gây sai; centroid điểm bị thiên lệch bề mặt nhìn thấy. Truck/Bus không có đối chứng; ô thiếu mẫu không được coi tốt hoặc 0 lỗi. Lượt xác nhận phải cùng class/kiểu lỗi nghi ngờ, thiếu 3 box thì dùng dự phòng trong trần hoặc giữ chưa kết luận. Ít nhất 2 box khác dùng để xác minh sau sửa; QC T6 là lượt riêng trên bản cuối.

Kiểm tra kỹ thuật: 7 kiểm thử ngưỡng/denominator/góc vòng tròn/thiếu dữ liệu và 5 kiểm thử công cụ Student đều đạt. Dữ liệu tổng hợp trong unit test chỉ dùng kiểm mã, không phải kết quả audit. Nhóm cần đối chiếu lại ngưỡng với kế hoạch, tự xem các box trong danh sách và ghi cảnh báo đúng/nhầm từ quan sát thật; chưa coi kiểm thử mã là xác nhận chất lượng nhãn.

4. Cập nhật sau xuất bản người học đã Save trên máy P1:

Đã xuất read-only Task100/Job89 (lo1) và Task101/Job90 (lo2), không tải media hoặc sửa annotation. Mỗi lô đủ sáu frame. Đối chiếu nhãn gốc với bản Save xác nhận đúng các thao tác đã báo:

| Lô | Box nguồn → bản Save (chưa lọc bán kính) | Thao tác đối chiếu được |
|---|---|---|
| lo1 | 220 → 217 | Sửa pp_id393 và 565; xóa pp_id676, 753, 171. |
| lo2 | 145 → 145 | Sửa ServerID18187, 18102, 18155, 18208; 18186 giữ nguyên và chưa xác định. |

`lo1_fixed.json` và `lo2_fixed.json` chứa nhãn đã Save, chỉ có metadata nhóm/task/trạng thái đã biết. Snapshot gốc xuất từ SDK, CSV và receipt giữ local; không đưa metadata opaque của gói nguồn lên fork. `fix_log.csv` có số đo trước/sau bảy hành động, là độ lớn thay đổi giữa nhãn nguồn và bản người học lưu, không phải sai số so với Gold. Chưa tự gán E7 hoặc mức lỗi chỉ từ độ lớn thao tác; `rechecked` vẫn để trống cho các sửa mới.

Lệnh đo lại:

```powershell
.venv\Scripts\python.exe -X utf8 src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json --flags local/flags_after_lo1_lo2.csv
```

**Báo cáo sau sửa hiện là bản tổng hợp một phần:** chỉ lo1/lo2 dùng file đã xuất; lo3–lo6 vẫn dùng nhãn nguồn vì chưa nhận bản xuất sau Save của các máy giữ task. Mỗi mục báo cáo ghi `report_scope` và `input_version` kèm hash để phân biệt. Không coi đây là sáu bản cuối hoặc hoàn tất QC.

| Lô | E2 trước → sau | E3 trước → sau | E6 trước → sau |
|---|---:|---:|---:|
| lo1 | 90 → 87 | 2 → 2 | 18 → 17 |
| lo2 | 15 → 13 | 10 → 8 | 1 → 1 |

Tổng cờ giảm 516 → 508 trên bộ đầu vào một phần này. Cờ L-SIZE lo2 không còn vượt ngưỡng sau chỉnh; hai Cyclist P2 căn theo guideline khi điểm mây không rõ vẫn cần xác minh nên không dùng việc cờ biến mất để khẳng định sửa đúng. Hai box cây và box trên dải cỏ bị xóa theo quan sát người học là lỗi lẻ E6, không chứng minh cả class Cyclist/Car bị lỗi độ cao. QC T6 và các lượt xác minh sửa mới chưa được tự điền.


## Cập nhật đủ sáu bản Save và QC

Phần “tổng hợp một phần lo1/lo2” phía trên mô tả lần xuất đầu, không còn là bộ đầu vào cuối. batch_report_sau_sua.json hiện đọc đủlo1_fixed…lo6_fixed; tổng1073box trước lọc50m,496 dòng cờ thăm dò (516 ở nguồn). Mỗi mục có input_version và hash. Nhãn không đổi sau khi rút mẫuQC;60/60mẫu đã được người học đánhOK, không dùng số0 của mục chưa triển khai để suy không lỗi.

Ví dụ script bỏ sót/cảnh báo cần dè dặt: H4 không phát cờ L-YAW nhưng P4 báo hai Cyclist993/584 ngược đầu–đuôi. Đây là lỗi box lẻ, không chứng minh ngưỡng L-YAW cả lô sai. E6 rule ít điểm không đồng nghĩa không có vật, và E2 phụ thuộc ground hợp lệ. Lo4 Car và lo6 Car/Cyclist còn đạt điều kiện số H2/H1 nhưng chưa đủ xác minh đúng giả thuyết; quyết địnhHold đã được duyệt. Các cờ khác chưa đủ số/đối chứng không tự gọi là false positive.

Không đo lại ground/geometry bằng quan sát AI; không tìm gold hoặc đáp án. Kiểm thử liên quan đã chạy7test_batch_plan +5test_tools đạt với PYTHONUTF8=1. Full unittest discovery trước đó chưa hoàn chỉnh vì thiếupytest cho test_cvat_io/test_vault; không sửa môi trường/checker để lách.
