# TEAM · Day 25

- Mã nhóm: NHOM47
- Lớp: L2 (Lead đã xác nhận cho Day 25)
- Lead: Hải (P1).

Mỗi người có một mã vai `P1` … `P5`; dùng đúng mã này trong mọi nhật ký. T4 có 3 vòng, sau mỗi vòng lô chuyển sang người kế tiếp, nên mỗi lô qua 3 người. `lo1` … `lo6` trong bảng là 6 lô; số lô trong ô là lô bạn phụ trách ở vòng đó.

## Thành viên

Mỗi người một dòng. Giữ nguyên cột MSSV vì `labkit` đối chiếu cột này với tên tệp báo cáo cá nhân.

| MSSV | Họ và tên | Mã vai | Phần việc |
| --- | --- | --- | --- |
| 2A202604047 | Phạm Hải | P1 | Lead, điều phối, phụ trách script |
| 2A202603332 | Phạm Văn Dương | P2 | Phụ trách hướng dẫn |
| 2A202603353 | Lê Trần Phi Hùng | P3 | Phụ trách nhật ký và báo cáo lỗi model |
| 2A202603325 | Nguyễn Nhật Hạ | P4 | Phụ trách QC |

Họ tên và MSSV đối chiếu từ `TEAM.md` của repo Day 23 NHOM47 đã có trên máy. Mã vai theo yêu cầu Lead ở Day 25; Lead đã xác nhận vai chuyên trách và chia máy ngày 11/12/2026. Chỉ dùng P1–P4 trong nhật ký lỗi.

Giữ nguyên MSSV thật trong bảng và tên báo cáo cá nhân. **Lỗi tương thích cần báo Coach:** `labkit/git_gate.py` chỉ nhận MSSV toàn chữ số trong `team_members` và `MEMBER_REPORT`, nên không nhận MSSV thật dạng `2A...` của nhóm. Không rút gọn MSSV hoặc sửa checker Student để vượt checkpoint. Mốc `plan` chỉ soát kế hoạch; chưa coi roster hay hồ sơ `lock`/`submit` đạt vì lỗi này còn chờ hướng dẫn chính thức.

## Chia vòng

**Nhóm 3 người**

| Vòng | P1 | P2 | P3 |
| --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3, lo4 | lo5, lo6 |
| 2 · Mở box và sửa | lo5, lo6 | lo1, lo2 | lo3, lo4 |
| 3 · Xác minh sau sửa | lo3, lo4 | lo5, lo6 | lo1, lo2 |

**Nhóm 4 người**

| Vòng | P1 | P2 | P3 | P4 |
| --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3, lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3, lo4 | lo5 |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3, lo4 |

**Nhóm 5 người**

| Vòng | P1 | P2 | P3 | P4 | P5 |
| --- | --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3 | lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3 | lo4 | lo5 |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3 | lo4 |

| Vai trò | Thành viên |
| --- | --- |
| Phụ trách hướng dẫn: kế hoạch, mã lỗi, luật quyết định, nguyên nhân gốc | P2 |
| Phụ trách script: `batch_checks.py`, `fix_lot.py` | P1 |
| Phụ trách nhật ký: nhật ký mở box và sửa, ngân sách, báo cáo lỗi model, phiếu lỗi | P3 |
| Phụ trách QC: QC ≥ 60 box, `qc.csv`, `decision.md` | P4 |
| Nhắc giờ, đổi vòng, tên tệp, slide | P1 điều phối; nhóm có 4 người |

## Máy giữ task gốc

Lead đã xác nhận chia máy dưới đây. Task ở nguyên máy, người đổi chỗ theo bảng xoay vòng **nhóm 4 người** chính thức phía trên; các bảng nhóm 3 và 5 chỉ giữ làm tham chiếu. P2 và P3 đã gửi biên nhận setup qua Lead; chưa kiểm độc lập trực tiếp các máy đó. Đã nhận biên nhận bản Save lo6 và nội dung ba bản nháp từ máy P4; Lead đã xác nhận lo6 P1 bốn lượt, P2 hai lượt, không mở lại.

| Máy | Task gốc được giữ | Dữ liệu local | Task ID / Job ID |
| --- | --- | --- | --- |
| P1 | lo1, lo2 | Đủ lo1–lo6 để tổng hợp | lo1: Task 100 / Job 89; lo2: Task 101 / Job 90 |
| P2 | lo3, lo4 | Có đủ lo1–lo6 local theo biên nhận; chỉ giữ task lo3–lo4 | lo3: Task 5 / Job 5; lo4: Task 6 / Job 6 |
| P3 | lo5 | lo5 | Task 44 / Job 44 (theo biên nhận máy P3) |
| P4 | lo6 | lo6 | Task 26 / Job 27 (theo biên nhận máy P4) |

Trên máy P1, lệnh tạo task phải có `--lot 1 --lot 2`; không bỏ tùy chọn `--lot`. Đã tạo hai task `D25-NHOM47-lo1` và `D25-NHOM47-lo2` ngày 11/12/2026; xác minh lúc 16:49 GMT+7: mỗi task 6 frame, lo1 có 220 box và lo2 có 145 box, counts theo class và danh sách frame khớp nguồn. Đây là xác minh nạp task, chưa phải quan sát hoặc kết quả audit/QC. Không tạo task lo3–lo6 trên máy P1.

Theo biên nhận P2 gửi qua Lead: Python 3.12.10, CVAT server/SDK 2.83.0, numpy 2.5.5, scipy 1.18.1; setup lo3/lo4 báo sẵn sàng. Lo3 có 183 box (Car 138, Cyclist 38, Pedestrian 7), lo4 có 170 box (Car 135, Cyclist 30, Pedestrian 5), mỗi lô 6 frame khớp danh sách kế hoạch; import không bỏ qua box. P2 xác nhận đã mở **0 lượt** box của sáu lô Day25, kể cả T1. Đây chỉ là xác nhận của P2, không đại diện số lượt của cả nhóm. Repo máy P2 mới ở `90acd15` tại thời điểm báo cáo nên cần lấy cập nhật T3 `09b3eb2` trước vòng 1. Task/Job ID là riêng từng máy, không dùng Task 5/6 của P2 để mở task trên P1.

Làm lô nào thì ngồi máy giữ task của lô đó; máy chung giữ đủ 6 lô (xem [RULES](RULES.md)). Mỗi người ghi một quyết định mình đã đổi sau khi mở box, đưa vào slide 4.

Theo biên nhận máy P3 gửi qua Lead: lo5 Task44/Job44 có đúng sáu frame, annotation hiện có 179 shape và được giữ nguyên; không chạy lại `prelabel.py create` hay import đè. Nguồn phát hành có 182 box; chênh lệch này chưa chứng minh lỗi hoặc xác định ai đã sửa/xóa. Lead xác nhận lo5 chưa có ai soi trước khi P4 bắt đầu vòng 2: 0 lượt đã dùng tại thời điểm xác nhận, không đại diện các lô khác. P4 được thực hiện ba lượt vòng 2 theo danh sách kế hoạch sau ánh xạ ID trên bản Save hiện tại; hai lượt vòng 3 dành P1, một lượt dự phòng chưa dùng. Chưa ghi audit/fix log cho các lượt chưa thực hiện. Vòng 1 P3 đọc báo cáo T3; vòng 2 P4 làm lo5 tại máy P3; vòng 3 P1 xác minh trên bản sau sửa.

Trên máy P2 (CVAT 2.83.0, cvat-sdk 2.83.0), đã tạo hai task `D25-NHOM47-lo3` và `D25-NHOM47-lo4` ngày 11/12/2026 bằng `--lot 3 --lot 4`. Khi nạp, mỗi task có 6 frame; lo3 có 183 box (Car 138, Cyclist 38, Pedestrian 7), lo4 có 170 box (Car 135, Cyclist 30, Pedestrian 5); danh sách frame và counts theo class khớp `prelabel.json`. Từ vòng 2, annotation của hai task đã được P3 sửa tay theo `ket-qua/audit_log.csv`.

Cập nhật sau khi nhận file máy P3: P4 đã làm vòng2 lo5, xóa pp_id407/124/885 và báo Save Job44. P1 đã đối chiếu bản nhận179 box với nguồn182: đúng ba box bị xóa, không có thay đổi hình học/class khác ở ngưỡng1e-5. Lead đã làm rõ: mỗi box được xem liên tục một lượt, các thao tác sửa bị tính nhầm thành mở lại trong bản gửi. Lo5 thực tế dùng3/6 lượt; sáu dòng thao tác bổ sung được đính chính opened=N, giữ lịch sử. Còn hai lượt vòng3 cho P1 và một lượt dự phòng chưa dùng. Xác nhận0 lượt phía trên chỉ nói thời điểm trước P4 làm. Tổng lượt hiện ghi nhận lo1–lo5 là27, chưa thay xác nhận lo6 hay tổng toàn nhóm.

Theo biên nhận P4: lo6 đã qua vòng2 P1 và vòng3 P2, đã nhận JSON Save Job27 đủ sáu frame, 186 box (Car125/Cyclist57/Pedestrian4). Đối chiếu nguồn192 xác nhận sáu box bị xóa: pp_id400,780 tại s01f43; 666 tại s01f56; 868 tại s02f34; 476,811 tại s05f41. pp_id400 được xác định bằng JSON cho Car chưa nêu ID trong biên nhận. pp_id811 là p13 trên nguồn gốc, biên nhận ghi p12 ở phiên bản vòng3; dùng frame+pp_id làm khóa. Đã nhận nội dung ba bản nháp qua chat, Task26/Job27. Bản nháp ban đầu có năm sự kiện và ô tổng lượt chưa điền. Lead sau đó xác nhận trực tiếp P1 bốn lượt (868/476/780/400), P2 hai lượt (811/666), mỗi box một lượt liên tục, không mở lại. Đã gộp sáu sự kiện vào audit log; lượt thứ tư vòng2 dùng một dự phòng, lo6 đã dùng6/6 và không còn lượt T4. Mức độ riêng pp_id400 chưa cung cấp nên để trống. Tổng đã ghi nhận sáu lô là33 lượt; lo5 còn hai lượt vòng3 P1 và một dự phòng, chưa coi T4/QC hoàn tất. Các giá trị rechecked trong bản nháp không được dùng xác nhận lại toàn bộ sáu thao tác xóa. Đã tổng hợp bản Save đủ sáu lô; QC độc lập, kết luận T5–T6 vẫn chưa hoàn tất.

Cập nhật sau vòng3 lo5: Lead xác nhận P1 xem pp_id810/s02f33 và pp_id801/s04f13 mỗi box một lượt liên tục, không mở lại; xóa cả hai vì báo không thấy vật trên camera và không có điểm mây, đã Save Job44. Bản nhận mới có177 box (Car120/Cyclist49/Pedestrian8), đối chiếu bản179 đúng hai xóa này. Đã thêm hai dòng vòng3; lo5 dùng5/6, còn1 dự phòng. Tổng nhật ký hiện35/40: lo1=5,lo2=5,lo3=7,lo4=7,lo5=5,lo6=6. Không cần mở lại theo thẻ vòng3 cũ. Phần ngân sách/trạng thái33 lượt và hai lượt lo5 chưa làm phía trên là hồ sơ trước cập nhật này. QC T6 vẫn chưa hoàn tất.

QC T6 đã hoàn tất60/60OK: P1=18(lo1/2), P2=22(lo3/4), P3=10(lo5), P4=10(lo6), seedNHOM47, mỗi lô>=8. Quyết định ban đầu được Lead duyệt: Release lo1/lo2/lo3/lo5, Hold lo4/lo6 vì còn thiếu xác minh đúng giả thuyết; chưa tạo taglock/submit và chưa xác nhận hoàn tất phản biện/cá nhân.

Coach đã hướng dẫn qua người học rằng định dạng MSSV ghi như hiện tại và Coach có cách kiểm riêng. Nhóm giữ nguyên MSSV thật2A... và tên báo cáo, không sửa checker Student hoặc ghi lệnh lock/submit đạt khi còn lỗi regex. P1–P4 đã duyệt báo cáo cá nhân/exit ticket; các phần không có ghi nhận/T7–T8 vẫn nêu đúng giới hạn.
