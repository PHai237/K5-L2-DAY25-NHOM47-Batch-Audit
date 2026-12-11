# Pre-label có tiết kiệm công không · Nhóm NHOM47

Trạng thái: đã chuẩn bị pre-label và đo baseline so với CSV v1 Day 24; **chưa có lượt sửa 10 box và Save của người học trong T1 Day 25**. Không dùng baseline này thay kết quả thực hành.

Frame Day 24 đã đo: **s05f05** · pre-label: `local/t1_pp.json` / `local/t1_pre.csv` · CSV tham chiếu: `local/day24_v1.csv`. Bản sau khi người học sửa dự kiến `local/t1_final.csv`, hiện chưa có.

Task T1 riêng: **102**, Job **91**, tên `D25-NHOM47-T1-s05f05`; đã nạp 30 cuboid cho đúng một frame. Không dùng hoặc ghi đè task Day 24 hay task của sáu lô. Người học xử lý 10 box đầu theo pp_id 0–9 rồi Save; chưa có xác nhận lượt này hoàn tất.

Nguồn CSV v1 được bàn giao từ repo Day 24, commit `37b01274c2b8f313c9ebb2b2db0d7badb9061bfb`, đường dẫn `ket-qua/snapshots/r2_L1_K2.csv`; SHA256 `8191e17ee67ff9e51d54037a6b6047e02e56958b728eef07743d4485f75e5b68`. Đã đối chiếu hash với metadata và nguyên byte CSV tại commit nguồn. Đây là v1 của riêng L1, chưa đồng nghĩa cả nhóm Day 24 hoặc QC5 đã hoàn tất. s05f05 được chọn từ các frame L1 hiện có để triển khai T1 theo yêu cầu Lead; không ghi thành frame Coach chỉ định riêng khi chưa có thông tin đó.

PointPillars chạy CPU bằng venv Day 24 trên một frame, Config() mặc định có nguồn: passes=4, score_thr=0.1, min_points=0, range_m=50. Kết quả 30 box (22 Car, 8 Cyclist); không tune hoặc dùng nhãn tham chiếu để sinh prediction.

Lệnh baseline: `python scripts/prelabel.py cost local/t1_pre.csv local/day24_v1.csv --frame s05f05`. Chỉ xét frame s05f05 trong bán kính ngang 50 m, theo công cụ chính thức.

| So sánh | Giữ nguyên | Sửa | Xóa | Thêm | Công sửa (0,3·xóa + 1·thêm + 0,5·sửa) |
|---|---:|---:|---:|---:|---:|
| pre-label → bản bạn sửa | | | | | |
| pre-label → Day 24 v1 | 13 | 2 | 15 | 1 | 6,5 |
| bản bạn sửa → Day 24 v1 | | | | | |

So với 16 box tham chiếu Day 24 v1 của frame này, công cụ tính công vẽ mới 16 và công sửa 6,5: mức tiết kiệm theo phép so này là khoảng 59,4%. Đây không phải thời gian thực tế hoặc công người học vừa sửa ở T1. Hai hàng còn lại chờ bản sau sửa và Save thật.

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
