# Kế hoạch kiểm định · Nhóm NHOM47

Bản chuẩn bị T2 để Lead duyệt trước khi push. Chưa phân tích hình học hoặc mở box của 6 lô. Các ngưỡng dưới đây là đề xuất trước khi xem dữ liệu, không phải kết quả đo hoặc lỗi đã phát hiện. Chỉ bắt đầu T3 sau khi xác minh bản kế hoạch đã push lên GitHub trước 15:00 (GMT+7).

## 1. Giả thuyết (≥ 3, mỗi giả thuyết có cách bác bỏ)

Áp dụng đối xứng cho lo1–lo6, không đoán lô nào được cài lỗi. Đơn vị phân tích là class × lô; chỉ xét box trong bán kính ngang 50 m ở T3. Một ô cần ít nhất 10 box thuộc ít nhất 2 frame; thiếu mẫu ghi chưa đủ bằng chứng, không mặc nhiên coi tốt. Khi so liên lô cần ít nhất 2 lô đối chứng cùng class đủ mẫu; nếu không có thì giữ cảnh báo thăm dò, chưa kết luận lỗi riêng của lô.

- H1 (L-Z): một class có đáy box lệch độ cao có hệ thống. Đặt `delta_ground = (z − h/2) − ground_z`; báo cả trung vị có dấu `median(delta_ground)` và trung vị sai lệch tuyệt đối `median(abs(delta_ground))`, kèm `n_ground_valid`, số frame ground hợp lệ và số box không ước lượng được ground. Ground không hợp lệ phải loại khỏi hai trung vị, không thay bằng 0. Cảnh báo thăm dò khi độ lệch trung vị đáy so với tham chiếu README > 0,25 m, hoặc trị tuyệt đối của trung vị có dấu > 0,30 m, hoặc trung vị sai lệch tuyệt đối > 0,30 m; luôn nêu số mẫu và giới hạn. Để xem xét kết luận đủ bằng chứng về lỗi riêng của lô, cần ít nhất 10 mẫu ground hợp lệ thuộc ít nhất 2 frame, độ lệch so với README > 0,25 m, trị tuyệt đối của trung vị có dấu so với ground > 0,30 m và khác trung vị các lô đối chứng > 0,20 m, rồi xác minh quan sát theo mục 4. Trung vị sai lệch tuyệt đối lớn nhưng trung vị có dấu nhỏ chỉ cho thấy sai lệch/độ phân tán cần kiểm thêm, chưa chứng minh dịch cùng hướng. Bác bỏ giả thuyết lệch có hệ thống trên ô đã đo đủ khi tiêu chí tương ứng không đạt; thiếu ground hoặc đối chứng thì ghi chưa kiểm được/chưa đủ bằng chứng, không coi là bác bỏ.
- H2 (L-SIZE): một class có kích thước sai lặp lại. Phát cảnh báo khi đạt một trong hai nhánh: (A) ít nhất một cạnh trung vị khác trung vị cùng class ở các lô đối chứng > 15%, kể cả cạnh đó vẫn nằm trong Bảng 4.3; hoặc (B) > 50% box nằm ngoài ít nhất một khoảng Bảng 4.3 và có ít nhất một cạnh trung vị nằm ngoài khoảng tương ứng. Không yêu cầu đồng thời cả ba điều kiện của hai nhánh. Nếu đã đo đủ mà không nhánh nào đạt thì bác bỏ dấu hiệu kích thước theo giả thuyết này; thiếu đối chứng chỉ khiến nhánh A chưa đánh giá được, không vô hiệu nhánh B. Cảnh báo là thăm dò; phải đối chiếu LiDAR, quan sát hình dạng/độ khít và xác minh theo mục 4 trước khi kết luận lỗi cả lô. Không dùng riêng kích thước để khẳng định class hoặc suy ra hệ số sửa.
- H3 (L-XY): một class lệch tâm trên mặt bằng cùng hướng. Chỉ dùng box có ít nhất 12 điểm LiDAR trong hộp; cần ít nhất 10 box hợp lệ ở 2 frame. Dấu hiệu dự kiến: độ dài vector trung vị sai lệch tâm hộp so với tâm điểm > 0,30 m, ít nhất 70% vector có tích vô hướng dương với vector trung vị, và vector trung vị khác đối chứng > 0,20 m. Bác bỏ khi một điều kiện không đạt trên ô đã đo đủ; thiếu dữ liệu/đối chứng ghi chưa đủ bằng chứng. Vector lệch tâm điểm LiDAR chỉ là chỉ số thăm dò, không mặc nhiên là tham số dịch sửa. Cần xét thiên lệch do bề mặt nhìn thấy, hướng cảm biến và che khuất, rồi đối chiếu camera/Side trước khi giải thích; chỉ số này không tự chứng minh lỗi.
- H4 (L-YAW): Cyclist quay ngược so với dòng xe gần đó. Với mỗi Cyclist lấy Car gần nhất trong cùng frame, khoảng cách ≤ 8 m; cần ít nhất 10 cặp ở 2 frame. Dấu hiệu dự kiến: > 50% cặp lệch yaw > 135° và tỉ lệ đó cao hơn trung vị đối chứng > 30 điểm phần trăm. Bác bỏ khi một điều kiện không đạt. Dù đạt vẫn phải xác nhận hướng ở ít nhất 2 box bằng camera trước khi kết luận; xe đi ngược chiều có thể tạo cảnh báo nhầm.

Không đạt ngưỡng chỉ bác bỏ giả thuyết cụ thể trên phạm vi đã đo, không chứng minh lô không có lỗi khác. Sai lệch giống nhau ở nhiều lô được ghi là điểm yếu chung của model; không dùng riêng nó để kết luận lô bị lỗi riêng.

Truck và Bus chỉ xuất hiện ở lo2 theo thống kê class hiện có nên không có lô đối chứng cùng class. Vẫn cho phép cảnh báo thăm dò bằng tham chiếu vật lý trong README/Bảng 4.3, ground và điểm LiDAR khi có dữ liệu hợp lệ; phải nêu số mẫu và phần chưa kiểm. Không dùng việc thiếu đối chứng để ghi 0 lỗi hoặc tự kết luận lỗi hệ thống riêng của lo2. Bus có ít box theo counts nên đặc biệt phải giữ giới hạn thiếu mẫu.

## 2. Thống kê sẽ tính (script)

| Chỉ số | Theo class | So với | Ngưỡng cảnh báo |
|---|---|---|---|
| Số box và số frame hợp lệ | Mọi class, từng lô | Điều kiện đủ mẫu | n ≥ 10 và ≥ 2 frame |
| Trung vị đáy; trung vị delta_ground có dấu và trung vị abs(delta_ground); n_ground_valid, số frame hợp lệ, số box thiếu ground | Car, Truck, Bus, Cyclist, Pedestrian | README, mặt đất local và liên lô | H1 thăm dò: > 0,25 m hoặc abs(trung vị có dấu) > 0,30 m hoặc trung vị tuyệt đối > 0,30 m; điều kiện đủ bằng chứng theo mục 1 và 4 |
| Trung vị dài/rộng/cao; tỉ lệ ngoài khoảng | Mọi class | Bảng 4.3 và liên lô | H2: chênh một cạnh trung vị > 15% HOẶC (> 50% ngoài và có cạnh trung vị ngoài); cần LiDAR/quan sát để xác minh |
| Vector sai lệch tâm hộp/tâm điểm và tỉ lệ cùng hướng | Mọi class đủ điểm | Điểm local và liên lô | H3: > 0,30 m; ≥ 70%; chênh > 0,20 m; chỉ thăm dò, không tự lấy làm tham số sửa |
| Tỉ lệ Cyclist lệch yaw với Car gần nhất | Cyclist, Car | Car ≤ 8 m và liên lô | H4: yaw > 135°; tỉ lệ > 50%; chênh > 30 điểm phần trăm |
| Số/tỉ lệ box nhận từng mã E1–E8 và trạng thái kiểm từng mã | Class × lô | Box đã đánh giá hợp lệ cho từng rule, cùng phạm vi | Nêu tử/mẫu, số chưa đánh giá và phạm vi rule; không tự chuyển cờ E thành chẩn đoán L |

Phạm vi tự động hiện tại chỉ xác định bằng đọc code starter, chưa chạy trên sáu lô. T3 phải cập nhật trạng thái triển khai và số mẫu đã đánh giá thực tế cho từng mã:

| Mã | Trạng thái rule hiện tại | Cách ghi số liệu và giới hạn |
|---|---|---|
| E1 | Chưa có rule box; H4 chỉ là dấu hiệu theo lô dự kiến | Ghi chưa triển khai/chưa kiểm; cần xác nhận hướng bằng quan sát, không ghi 0 lỗi |
| E2 | Có rule_base | Báo số cờ/số box có ground hợp lệ, nêu số thiếu ground; 0 cờ chỉ có nghĩa không vượt rule trên số đã kiểm |
| E3 | Có rule_size | Báo số cờ/số box được rule đánh giá; nêu ngưỡng thực dùng, không đồng nhất mọi cờ kích thước với lỗi thật |
| E4 | Chưa có rule tự động xác nhận đúng class | Ghi chưa kiểm; cần quan sát công năng/hình dạng, không ghi 0 lỗi vì chưa triển khai |
| E5 | Không thể xác nhận vật bị bỏ sót từ danh sách box đơn thuần; chưa có phép đo tự động phù hợp | Ghi chưa kiểm; cần quét frame bằng quan sát, báo riêng số vật thiếu/frame đã quét, không ghi 0 lỗi |
| E6 | Có rule_points, chỉ báo ít điểm để nghi ngờ | Báo số cờ/số box đánh giá được; ít điểm không tự chứng minh box ma |
| E7 | Chưa có rule box; H3 chỉ là chỉ số thăm dò dự kiến | Ghi chưa triển khai/chưa kiểm; không coi vector tâm điểm là lỗi tâm đã xác nhận |
| E8 | Chưa có rule tự động xác nhận occluded đúng/sai | Ghi chưa kiểm; cần quan sát vật che và hướng nhìn, không ghi 0 lỗi |

Với loại chưa triển khai, không thể đo tự động hoặc chưa đủ dữ liệu, dùng `null`/"chưa kiểm" kèm lý do; không thay bằng số 0, đặc biệt E4, E5 và E8. Chỉ báo 0 cờ cho một rule thực sự đã chạy trên mẫu hợp lệ và giữ riêng kết luận quan sát của người kiểm.

Tham chiếu đáy (m) từ README: Car −1,74; Truck −1,65; Bus −1,73; Cyclist −1,56; Pedestrian −1,46. Không sửa các ngưỡng sau khi xem dữ liệu mà không ghi thay đổi.

Thống kê T2 lấy bằng `python check_setup.py --data data --cvat-url http://localhost:8080 --counts` ngày 11/12/2026, PASS đủ 6 lô; danh sách frame chỉ lấy khóa `frames`, không phân tích giá trị hình học, score, warn hoặc metadata khác. Gói đã được mở hợp lệ tại máy; không công bố mật khẩu hoặc thông tin lưu trữ mật khẩu. Số đếm dưới đây là tổng theo class do lệnh setup trả về, chưa lọc theo bán kính 50 m.

| Lô | Số box theo class | Danh sách frame |
|---|---|---|
| lo1 | Car 142; Cyclist 69; Pedestrian 9; Truck 0; Bus 0 | s01f29, s01f59, s03f21, s03f49, s04f15, s05f39 |
| lo2 | Car 82; Cyclist 34; Pedestrian 14; Truck 11; Bus 4 | s01f05, s01f44, s02f22, s03f33, s04f12, s05f28 |
| lo3 | Car 138; Cyclist 38; Pedestrian 7; Truck 0; Bus 0 | s01f33, s03f14, s03f45, s04f59, s05f12, s05f24 |
| lo4 | Car 135; Cyclist 30; Pedestrian 5; Truck 0; Bus 0 | s02f06, s02f27, s03f52, s04f07, s04f27, s05f09 |
| lo5 | Car 123; Cyclist 49; Pedestrian 10; Truck 0; Bus 0 | s01f18, s01f40, s02f33, s04f13, s04f58, s05f19 |
| lo6 | Car 128; Cyclist 59; Pedestrian 5; Truck 0; Bus 0 | s01f43, s01f56, s02f34, s03f57, s04f47, s05f41 |

Các ô ít box có thể không đủ mẫu cho giả thuyết tương ứng; chưa đủ mẫu là giới hạn, không phải kết luận lỗi hay không lỗi. Phân bổ 40 lượt giữ nguyên giữa các lô, chưa dùng số đếm để phỏng đoán kiểu lỗi.

## 3. Ngân sách 40 lần mở box

T1 dự kiến dùng frame Day 24 riêng nên không dùng lượt soi của 6 lô. Cột T1 là phân bổ dự kiến 0, chưa thay xác nhận số lượt toàn nhóm. Trước push, P1 cần xác nhận không ai đã mở box của 6 lô; nếu có thì điền lượt thật và trừ phần dự phòng để tổng vẫn là 40.

| Batch | T1 dự kiến | Vòng 2 | Vòng 3 | Dự phòng | Tổng |
|---|---:|---:|---:|---:|---:|
| lo1 | 0 | 3 | 2 | 2 | 7 |
| lo2 | 0 | 3 | 2 | 2 | 7 |
| lo3 | 0 | 3 | 2 | 2 | 7 |
| lo4 | 0 | 3 | 2 | 2 | 7 |
| lo5 | 0 | 3 | 2 | 1 | 6 |
| lo6 | 0 | 3 | 2 | 1 | 6 |
| **Cộng** | **0** | **18** | **12** | **10** | **40** |

Vòng 1 chỉ đọc báo cáo sau cổng push, chưa mở box. Vòng 2 mỗi lô: 1 box ngẫu nhiên và tối đa 2 box nhận dấu hiệu mạnh nhất, ưu tiên khác frame, phủ class bị cảnh báo; nếu không có cảnh báo thì lấy cả 3 ngẫu nhiên. Chọn trước danh sách để không mở mò. Seed lấy mẫu ngẫu nhiên là `NHOM47-T4`; sắp pool theo `(lot, frame, box_id)` trước khi lấy mẫu bằng `random.Random("NHOM47-T4")`. Box trùng giữa các tiêu chí chỉ chọn một lần, lấy bù từ pool còn lại.

Điều kiện xác nhận 2/3 chỉ xét 3 box thuộc đúng class và kiểu lỗi đang nghi ngờ. Box ngẫu nhiên không liên quan không đưa vào mẫu xác nhận để bác bỏ giả thuyết. Nếu ba lượt ban đầu chưa có đủ 3 box liên quan, dùng dự phòng còn lại theo đúng trần từng lô để bổ sung; thiếu dự phòng hoặc thiếu box phù hợp thì giữ chưa kết luận, không tăng ngân sách hoặc tự đổi mẫu số thành 2/2. Phân bổ trong bảng giữ nguyên; lượt dự phòng đã dùng phải được ghi nhận.

Vòng 3 do người khác theo TEAM thực hiện: ít nhất 2 box khác vòng 2 để xác minh bản cuối; nếu không sửa, dùng 2 box ngẫu nhiên khác để kiểm bổ sung. Khi cần xác nhận hướng, dành ít nhất 2 lượt đã phân bổ để xem camera. Mỗi lần mở, kể cả mở lại cùng box hoặc bản sửa, ghi riêng một dòng `opened=Y`, reviewer P1–P4. Không mở box trong lúc tìm ID ngoài danh sách đã chọn.

P1 giữ tổng ngân sách; dự phòng chỉ dùng khi có câu hỏi cụ thể, ưu tiên ô thiếu bằng chứng và xác minh sửa. Chuyển dự phòng giữa lô phải ghi giờ, lý do và trần mới ở mục 5 trước khi mở. Không quá 40 lượt; QC T6 là lượt riêng theo luật bài.

## 4. Khi nào dừng, khi nào kết luận

- Một cảnh báo cần tối đa 3 box xác nhận cho mỗi giả thuyết trong trần của lô; ba box phải thuộc class và kiểu lỗi nghi ngờ. Bổ sung từ dự phòng nếu mẫu ban đầu chưa đủ box liên quan; dùng góc bên và camera khi cần. Nếu bằng chứng mâu thuẫn hoặc không đủ mẫu, ghi chưa kết luận, không sửa cả lô chỉ từ cờ script.
- Kết luận lỗi cả lô khi đủ mẫu, đạt tiêu chí tương ứng, khác rõ lô đối chứng và ít nhất 2 trong 3 box xác nhận liên quan cho thấy cùng kiểu lỗi. Không tính box ngẫu nhiên không liên quan vào mẫu số để bác bỏ. Ba box chỉ là xác nhận định tính; kết luận vẫn phải dẫn số đo cả ô class × lô và xác minh LiDAR/quan sát, đặc biệt H2. Thiếu đối chứng (Truck/Bus), thiếu box xác nhận hoặc thiếu ngân sách thì chỉ giữ cảnh báo thăm dò/chưa kết luận, không tự kết luận lỗi hệ thống riêng của lô. Nếu có nhiều kiểu lỗi mà ngân sách chưa đủ thì giữ Hold và nêu giới hạn.
- Chỉ coi chưa thấy lỗi cả lô trong phạm vi đã kiểm khi không tiêu chí đủ mẫu nào vượt ngưỡng và mẫu ngẫu nhiên không cho thấy cùng lỗi lặp. Không dùng điều này thay QC; quyết định cuối đợi T6.
- Sau sửa phải đo lại chỉ số, so trước/sau và kiểm ít nhất 2 box khác. Tệ hơn thì hoàn tác; chưa đủ bằng chứng thì Hold; còn lỗi cả lô thì Rework; đã sửa tốt hoặc chỉ còn lỗi lẻ thì Release theo README. Phân biệt lỗi chung model với lỗi riêng của lô.
- Dừng mở khi đạt trần lô hoặc 40 lượt cả nhóm. Dừng thử sửa khi không còn bằng chứng độc lập để xác minh. QC T6: seed `NHOM47`, ≥ 60 box và ≥ 8/lô; lô còn dưới 8 box hợp lệ giữ Hold và ghi `qc_shortfall` theo đề.

Phân công P1–P4 và xoay vòng theo TEAM. Lead đã xác nhận Level L2, vai chuyên trách, chia máy và Coach cho phép AI trong phạm vi SETUP/chuẩn bị T1–T2. Số lượt T1 của toàn nhóm vẫn cần xác nhận trước push. Tài liệu/kế hoạch có AI hỗ trợ chuẩn bị; nhóm cần tự đối chiếu từng ngưỡng với README/RULES/Bảng 4.3 và tự xác minh bằng số đo cùng quan sát tại lớp. Không gửi media, calibration, pre-label gốc hoặc mật khẩu cho AI.

## 5. Thay đổi sau khóa (ghi giờ và lý do)

Chưa khóa hoặc push. Sau push giữ nguyên nội dung gốc; thêm `thay đổi <hh:mm>: <nội dung> vì <lý do>` vào mục này khi cần điều chỉnh.

- thay đổi 16:46 (11/12/2026, GMT+7): ghi nhận đã push bản kế hoạch gốc ở commit `90acd154c7f774813fe79665e60a1d7860ab3cef` lên origin/main theo phê duyệt Lead; đã xác minh remote và nội dung trên GitHub. Push sau hạn 15:00, chưa có xác nhận Coach chấp nhận nộp muộn. Không đổi giả thuyết, ngưỡng, seed, counts/frame hoặc phân bổ 40 lượt; số lượt thực tế toàn nhóm vẫn chưa được xác nhận riêng.
- thay đổi 17:06 (11/12/2026, GMT+7, giờ ghi nhận): Lead xác nhận Coach đã chấp thuận cho tiếp tục T3 sau push muộn và cho AI hỗ trợ viết/chạy script T3. Đây là ghi nhận theo xác nhận của Lead, không sửa thời điểm push thực tế hoặc tự coi đạt hạn 15:00. Bắt đầu đo theo đúng giả thuyết và ngưỡng đã duyệt; giữ nguyên seed, counts/frame, phân công và ngân sách 40 lượt. Không tự xác nhận số lượt mở thực tế toàn nhóm hoặc thay người học quan sát/QC.
