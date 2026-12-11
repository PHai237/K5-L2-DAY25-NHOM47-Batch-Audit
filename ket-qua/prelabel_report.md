# Pre-label có tiết kiệm công không · Nhóm NHOM47

Trạng thái: Lead đã xác nhận xử lý 10 box và **Save** trên Job 91; đã xuất bản sau sửa bằng công cụ chính thức và chạy đủ ba phép so. Các nhận xét cá nhân về 3 box tin/không tin và ví dụ script bắt đúng/bỏ sót còn chờ người học bổ sung, không tự điền từ số liệu.

Frame Day 24 đã đo: **s05f05** · pre-label: `local/t1_pp.json` / `local/t1_pre.csv` · CSV tham chiếu: `local/day24_v1.csv` · bản sau khi người học sửa: `local/t1_final.csv`. Bản xuất sau Save có 15 cuboid, SHA256 `8842e8e4e9f91106ad6a6a8e01f983227118b3d93a3ff757ee2c7616d040fca1`.

Task T1 riêng: **102**, Job **91**, tên `D25-NHOM47-T1-s05f05`; ban đầu nạp 30 cuboid cho đúng một frame. Không dùng hoặc ghi đè task Day 24 hay task của sáu lô. Ngoài xử lý nhóm pp_id 0–9 theo yêu cầu T1, người học xác nhận đã chủ động xóa box sai. Bản sau Save phản ánh cả các thao tác xóa này, không chỉ riêng nhóm 10 box ban đầu.

Ghi nhận từ người học: nhiều box được chỉnh vì chưa bao phần gương; `pp_id=7` giữ vì quá xa, điểm mây không rõ. Đã đối chiếu thấy ID 7 còn trong bản cuối và không đổi hình học/class. Giữ nguyên vì chưa nhìn rõ không đồng nghĩa đã xác nhận box đúng hoặc tin model. Guideline Day 14 yêu cầu bao phần chìa ra như gương/thùng nhưng không bao dư; lý do quan sát từng box do người học cung cấp, không thay bằng suy đoán từ script.

Các ID nguồn 12–19, 21–25, 27–28 không còn trong bản xuất (15 ID, ngoài nhóm 0–9). Công cụ import có thể để trống thuộc tính ID số 0; bản xuất hiện có một hộp dùng định danh dự phòng `CVAT-18218`. Không dùng riêng việc thiếu chuỗi pp_id=0 để suy thành một lần xóa thêm; số xóa/thêm trong bảng do phép ghép box chính thức tính. Không sửa hoặc khôi phục annotation thay người học.

Nguồn CSV v1 được bàn giao từ repo Day 24, commit `37b01274c2b8f313c9ebb2b2db0d7badb9061bfb`, đường dẫn `ket-qua/snapshots/r2_L1_K2.csv`; SHA256 `8191e17ee67ff9e51d54037a6b6047e02e56958b728eef07743d4485f75e5b68`. Đã đối chiếu hash với metadata và nguyên byte CSV tại commit nguồn. Đây là v1 của riêng L1, chưa đồng nghĩa cả nhóm Day 24 hoặc QC5 đã hoàn tất. s05f05 được chọn từ các frame L1 hiện có để triển khai T1 theo yêu cầu Lead; không ghi thành frame Coach chỉ định riêng khi chưa có thông tin đó.

PointPillars chạy CPU bằng venv Day 24 trên một frame, Config() mặc định có nguồn: passes=4, score_thr=0.1, min_points=0, range_m=50. Kết quả 30 box (22 Car, 8 Cyclist); không tune hoặc dùng nhãn tham chiếu để sinh prediction.

Xuất sau Save: `python scripts/quality_3d.py fetch-job --host http://localhost:8080 --user <tài khoản nhập tại máy> --job 91 --out local/t1_final.csv --from-lot local/t1_pp.json --out-lot-json local/t1_final_boxes.json`.

Đã chạy `python scripts/prelabel.py cost <trước.csv> <sau.csv> --frame s05f05` cho ba cặp trong bảng. Chỉ xét frame s05f05 trong bán kính ngang 50 m, theo công cụ chính thức.

| So sánh | Giữ nguyên | Sửa | Xóa | Thêm | Công sửa (0,3·xóa + 1·thêm + 0,5·sửa) |
|---|---:|---:|---:|---:|---:|
| pre-label → bản bạn sửa | 11 | 4 | 15 | 0 | 6,5 |
| pre-label → Day 24 v1 | 13 | 2 | 15 | 1 | 6,5 |
| bản bạn sửa → Day 24 v1 | 8 | 5 | 2 | 3 | 6,1 |

Vẽ từ đầu 15 box trong bản người học vừa lưu có công quy ước 15; công so pre-label với bản này là 6,5, tương đương tiết kiệm khoảng 56,7% theo công thức. Công còn lệch so với 16 box Day 24 v1 giảm từ 6,5 xuống 6,1 sau thao tác. Đây là công quy ước từ ghép box, không phải thời gian đo thực tế hoặc xác nhận mọi box đã đúng.

Các cột giữ/sửa/xóa/thêm là kết quả ghép IoU BEV ≥0,5, áp ngưỡng class, tâm >0,3 m, yaw >10° hoặc cạnh >0,2 m. Vì vậy 4 box được công cụ tính là phải sửa không phải tổng số box người học đã kéo chỉnh; thay đổi nhỏ có thể vẫn được tính vào cột giữ. Bản sau sửa còn cần 2 xóa/3 thêm/5 sửa để khớp tham chiếu theo công cụ; không suy từ chênh 15 và 16 box rằng chỉ thiếu đúng một vật, cũng không gọi Day 24 v1 là Gold.

Đã chạy `checks.py` Day 24 trên `local/t1_pre.csv` với dữ liệu VF, xuất `local/t1_flags.csv`: 15 dòng cờ trên 30 box được đánh giá. Số dòng cờ không phải số box sai duy nhất hoặc lỗi thật đã xác nhận. Một lỗi script bắt đúng và một lỗi bỏ sót: **chờ người học quan sát**, chưa tự điền.

## 3 box tôi tin

| Frame | box_id | Class | pp_score | Vì sao tin |
|---|---|---|---|---|
| | | | | |

## 3 box tôi không tin

| Frame | box_id | Class | pp_score | Vì sao không tin |
|---|---|---|---|---|
| | | | | |

Tôi tin model ở <class / khoảng cách / tình huống> vì <bằng chứng>.
