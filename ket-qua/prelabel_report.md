# Pre-label có tiết kiệm công không · Nhóm NHOM47

Trạng thái: Lead đã xác nhận xử lý 10 box và **Save** trên Job 91; đã xuất bản sau sửa bằng công cụ chính thức và chạy đủ ba phép so. Lead đã bổ sung nhận xét tin 9 xe gần, ít tin box xa `pp_id=7` và xác nhận các ID bị xóa là những box mình chủ động loại. Đã điền 3 ví dụ không tin từ box xa và hai ID bị xóa; đã đối chiếu ID cờ checks.py với các box người học xác nhận chủ động xóa, có ví dụ có cờ và bỏ sót ở mục cuối.

Frame Day 24 đã đo: **s05f05** · pre-label: `local/t1_pp.json` / `local/t1_pre.csv` · CSV tham chiếu: `local/day24_v1.csv` · bản sau khi người học sửa: `local/t1_final.csv`. Bản xuất sau Save có 15 cuboid, SHA256 `8842e8e4e9f91106ad6a6a8e01f983227118b3d93a3ff757ee2c7616d040fca1`.

Task T1 riêng: **102**, Job **91**, tên `D25-NHOM47-T1-s05f05`; ban đầu nạp 30 cuboid cho đúng một frame. Không dùng hoặc ghi đè task Day 24 hay task của sáu lô. Ngoài xử lý nhóm pp_id 0–9 theo yêu cầu T1, người học xác nhận đã chủ động xóa box sai. Bản sau Save phản ánh cả các thao tác xóa này, không chỉ riêng nhóm 10 box ban đầu.

Ghi nhận từ người học: nhiều box được chỉnh vì chưa bao phần gương; `pp_id=7` giữ vì quá xa, điểm mây không rõ. Đã đối chiếu thấy ID 7 còn trong bản cuối và không đổi hình học/class. Giữ nguyên vì chưa nhìn rõ không đồng nghĩa đã xác nhận box đúng hoặc tin model. Guideline Day 14 yêu cầu bao phần chìa ra như gương/thùng nhưng không bao dư; lý do quan sát từng box do người học cung cấp, không thay bằng suy đoán từ script.

Phạm vi nhận xét tin cậy là 10 box đầu `pp_id=0–9`: người học thấy 9 xe gần xung quanh nhận diện rõ, chỉ box thứ tám (`pp_id=7`) ở xa nên ít tin. Đây là nhận xét về khả năng nhận diện vật thể trong mẫu đã xem, không phải độ chính xác 90% hay xác nhận kích thước của 9 box đều đúng. Các box gần vẫn cần chỉnh phần gương như đã ghi.

Với các box đã xóa ngoài mẫu 10 box, người học mô tả có box nằm ở vị trí trên cây/giữa đường nên cho là đáng xóa; chưa xác định được ID cụ thể từ mô tả. Người học ước lượng box ở xa hơn 50 m và cảm thấy điểm mây rất khó nhìn từ khoảng 30 m. Các mốc này là ước lượng khi quan sát, chưa đo xác nhận; không dùng riêng khoảng cách xa hoặc ít điểm để kết luận không có vật thật, cũng không coi 30 m là giới hạn cố định của dữ liệu.

Các ID nguồn 12–19, 21–25, 27–28 không còn trong bản xuất (15 ID, ngoài nhóm 0–9). Công cụ import có thể để trống thuộc tính ID số 0; bản xuất hiện có một hộp dùng định danh dự phòng `CVAT-18218`. Không dùng riêng việc thiếu chuỗi pp_id=0 để suy thành một lần xóa thêm; số xóa/thêm trong bảng do phép ghép box chính thức tính. Không sửa hoặc khôi phục annotation thay người học.

Đã đối chiếu ID của đủ 30 box gốc (`0–29`) với bản sau Save. Các ID số còn lại là `1–11, 20, 26, 29`, cộng một box ID dự phòng nêu trên. Theo xác nhận của người học, dùng 15 ID vắng mặt `12–19, 21–25, 27–28` làm danh sách box chủ động xóa. Chưa xác nhận ánh xạ box ID dự phòng với ID 0; không tự ghi ID 0 là đã xóa. Đối chiếu này chỉ xét ID, không mở lại hoặc đo hình học.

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

Đã chạy `checks.py` Day 24 trên `local/t1_pre.csv` với dữ liệu VF, xuất `local/t1_flags.csv`: 15 dòng cờ trên 30 box được đánh giá. Số dòng cờ không phải số box sai duy nhất hoặc lỗi thật đã xác nhận. Đã đối chiếu bên dưới với các box người học đã xác nhận xóa; không suy mã lỗi của cờ cũng đã được người học kiểm đúng.

Nhận xét “script bắt gần đúng” của người học ở đây nói về kết quả nhận diện/pre-label: 9 xe gần rõ và một xe xa khó kiểm. Nhận xét này không dùng làm bằng chứng script bắt đúng; ví dụ bên dưới được ghép ID trực tiếp từ CSV/prelabel/cờ và danh sách xóa đã xác nhận.

## 3 box tôi tin

| Frame | box_id | Class | pp_score | Vì sao tin |
|---|---|---|---|---|
| s05f05 | pp_id=1 | Car | 0.9539 | Xe gần xung quanh, em nhìn rõ và tin nhận diện được xe; vẫn phải kiểm phần gương. |
| s05f05 | pp_id=2 | Car | 0.9400 | Xe gần xung quanh, em nhìn rõ và tin nhận diện được xe; vẫn phải kiểm phần gương. |
| s05f05 | pp_id=3 | Car | 0.9296 | Xe gần xung quanh, em nhìn rõ và tin nhận diện được xe; vẫn phải kiểm phần gương. |

Ba ID trên được chọn làm ví dụ từ nhóm 9 xe gần mà người học đã xác nhận tin nhận diện trong `pp_id=0–9`, trừ `pp_id=7`. `pp_score` lấy từ đầu ra model, không phải mức tin cậy do người học chấm.

## 3 box tôi không tin

| Frame | box_id | Class | pp_score | Vì sao không tin |
|---|---|---|---|---|
| s05f05 | pp_id=7 | Car | 0.8725 | Xe ở xa, em không nhìn rõ điểm mây nên độ tin cậy thấp; em giữ nguyên vì chưa đủ căn cứ sửa hoặc xóa. |
| s05f05 | pp_id=12 | Cyclist | 0.7921 | Em đã chủ động xóa vì cho là box sai; ID này vắng trong bản sau Save. Chưa gắn được ghi chú vị trí cụ thể cho riêng ID này. |
| s05f05 | pp_id=13 | Car | 0.7381 | Em đã chủ động xóa vì cho là box sai; ID này vắng trong bản sau Save. Chưa gắn được ghi chú vị trí cụ thể cho riêng ID này. |

ID 12 và 13 được lấy làm hai ví dụ từ danh sách box đã xóa theo xác nhận của người học. Không mặc định chúng chính là box trên cây/giữa đường hoặc đã đo được ở ngoài 50 m. Đây là quyết định của người học, chưa phải nhãn chuẩn hay lỗi được AI xác minh.

Em tin model hơn khi nhận diện xe gần xung quanh vì em nhìn rõ 9 xe trong 10 box đầu. Với xe xa như `pp_id=7`, điểm mây khó nhìn nên em ít tin và giữ trạng thái chưa chắc chắn. Nhận diện đúng xe vẫn cần kiểm tra độ ôm của box, nhất là phần gương.


## Ví dụ checks.py có cờ và bỏ sót trên quyết định đã kiểm

Ghép ID CSV `p<n>` với pp_id bằng thứ tự prelabel và kiểm class/tọa độ nguồn, không coi `p13` là pp_id13. Dùng các box người học đã xác nhận chủ động xóa vì sai, không cần mở lại CVAT hoặc tạo nhãn mới.

| Trường hợp | Frame | ID CSV | pp_id | Class | Kết quả script | Quyết định người học đã có |
|---|---|---|---|---|---|---|
| Có cờ trên box đã xác nhận cần loại | s05f05 | p14 | 13 | Car | E8 / R_OCCLUSION_GEOMETRY | Người học chủ động xóa, ID13 vắng trong bản Save. |
| Bỏ sót box bị người học loại | s05f05 | p13 | 12 | Cyclist | Không có dòng cờ nào | Người học chủ động xóa, ID12 vắng trong bản Save. |

Trong15 ID người học xác nhận xóa,10 có ít nhất một cờ và5 không có cờ:12,15,16,18,28. Đây là mức bao phủ đối với riêng tập xóa đã biết, không phải recall/mAP trên nhãn chuẩn. Toàn bộ kết quả script có15 dòng cờ trên14 box phân biệt trong30 box nguồn.

Ví dụ đầu cho thấy script đưa đúng đối tượng cần kiểm vào danh sách; **chưa xác nhận mã E8 là nguyên nhân đúng** của box13. Quan sát đã báo chỉ xác nhận box bị loại, chưa chỉ rõ occlusion của riêng ID13. Vì vậy không đổi E8 thành E6, không gán cây/hàng rào hoặc vị trí cụ thể cho hai ID này, và không gọi đây là một ca E8 đã được kiểm độc lập. Ví dụ thứ hai là bỏ sót ở mức sàng lọc box người học cho là sai. T1 dùng quyết định người học và CSVv1, không có Gold để xác nhận mọi sửa/xóa.
