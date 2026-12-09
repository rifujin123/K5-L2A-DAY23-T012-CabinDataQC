# Báo cáo cá nhân · Day 23

> Bản nháp được trợ lý AI chuẩn bị từ code, kết quả chạy và ảnh mô phỏng cục bộ. Phạm Đức Mạnh cần đọc lại, tự giải thích hai hàm và bổ sung trải nghiệm cá nhân trước khi nộp. Chưa ghi nhận kiểm chéo của Lê Tuấn Khôi.

- MSSV: 2A202603079
- Họ và tên: Phạm Đức Mạnh
- Tên nhóm: T012 (K5 · L2A)
- Phần việc: TODO-4, TODO-5 — EAR và cấu trúc landmark khuôn mặt.
- Người kiểm chéo: Lê Tuấn Khôi.
- Nhánh làm việc: `2A202603079-ear-landmark`.

## Phần việc và bằng chứng

### 1. Triển khai có hỗ trợ AI

Trong `src/kiem_cabin.py`, đã thay `pass` ở hai hàm:

- `todo4_dms_ear`: tính EAR bằng quy ước của `cabin_chuan.py`; lấy trung vị EAR của các frame `eye=open` riêng từng clip và từng mắt; báo `ear_vs_nhan` khi EAR dưới 45% trung vị mở trong ít nhất 5 frame liên tục. Frame thiếu điểm/Outside không bị thay EAR bằng 0. Không có baseline hoặc baseline không dương thì bỏ phép so tương ứng. Gộp hai mắt cùng báo một đoạn thành một cờ, giữ chi tiết ngưỡng từng mắt. Đứt số frame làm ngắt đoạn.
- `todo5_bai3_cau_truc`: kiểm `trung_point_id`, `thieu_skeleton`, `occ_va_out`, `dao_trai_phai`. Phân biệt các group khuôn mặt khi kiểm trùng điểm/thiếu skeleton; skeleton Outside có dòng vẫn được tính là tồn tại. So sánh trái/phải theo ảnh cho mắt 14–21/22–29 và lông mày 0–4/5–9. Gom các frame liền nhau theo clip, group và mã quy tắc.

### 2. Kết quả kiểm thử trước tích hợp main (commit e880f9c)

Lệnh đã chạy: `python -B -m unittest discover -s tests -v`.

- 26/26 test đạt, gồm 14 test có sẵn và 12 phương thức test mới trong `tests/test_ear_landmark_qc.py`.
- TODO-4: 5 ca sai có chủ đích đều được phát hiện; 5 ca hợp lệ có 0 cờ.
- TODO-5: 5 ca sai có chủ đích đều được phát hiện; 5 ca hợp lệ có 0 cờ.
- Ca biên bổ sung: ngưỡng 45%, đoạn 4/5 frame, EAR mở thấp do kính, ngưỡng riêng từng mắt/clip, thiếu một mắt, thiếu tọa độ, frame bị đứt, thiếu toàn bộ landmark và hai group dùng cùng Point ID.

Kết quả trên `luyen/CAB-L01`:

| Phạm vi | Số cờ | Trúng | Cờ nhầm | Precision | Recall |
|---|---:|---:|---:|---:|---:|
| Riêng TODO-4/5 | 4 | 4 | 0 | 100% | 4/4 lỗi thuộc phạm vi này |
| Toàn script trước thay đổi | 24 | 16 lỗi riêng biệt | 0 | 100% | 16/26 = 61,5% |
| Toàn script sau thay đổi | 28 | 20 lỗi riêng biệt | 0 | 100% | 20/26 = 76,9% |

Recall 100% của phần việc chỉ tính bốn lỗi liên quan TODO-4/5 trong đáp án luyện. Lô luyện không có lỗi `thieu_skeleton`; quy tắc này được xác minh bằng ca tọa độ mô phỏng. Bảng trên ghi nhận giai đoạn trước tích hợp; kết quả mới có ở mục tích hợp main bên dưới.

Kết quả chi tiết nằm trong `ket-qua/2A202603079/ket_qua_kiem_thu.json`, `report_TODO45_CAB-L01.csv` và `cham_luyen.txt`.

### 3. Cờ CAB-B01 và ảnh bằng chứng

Riêng TODO-4/5 tạo 6 cờ trên 8 clip, 2.880 frame. Toàn script ở thời điểm commit e880f9c sinh 40 cờ trong `ket-qua/report_CAB-B01.csv`; đây là bản chạy tại thời điểm tích hợp TODO-4/5, không phải kết quả cuối của cả nhóm.

| Issue | Clip / đoạn | Quy tắc | Kết quả đối chiếu mẫu và hướng xử lý |
|---|---|---|---|
| I-032 | cab_1003 / 154–171 | ear_vs_nhan | Frame 162 có mắt mở và lóa kính, EAR trái 0,0346 dưới ngưỡng 0,0945; cần sửa landmark mắt trái, không tự đổi eye=closed. |
| I-033 | cab_1004 / 92–109 | ear_vs_nhan | Frame 100 có hai mắt nhắm nhưng eye=open; cần kiểm toàn đoạn, sửa nhãn eye và đối chiếu sự kiện. |
| I-034 | cab_1002 / 30–60 | dao_trai_phai | Frame 45 cho thấy mắt và lông mày bị đảo ID trái/phải theo ảnh. |
| I-035 | cab_1005 / 200–209 | trung_point_id | Frame 204 có hai ID 20, thiếu ID 21 trong group F1. |
| I-036 | cab_1006 / 220–230 | occ_va_out | Frame 225: điểm 27 có cả occluded=1 và outside=1. |
| I-037 | cab_1006 / 20–80 | thieu_skeleton | Frame 50 thiếu toàn bộ longmayphai (5–9), chỉ còn 45 dòng landmark. |

Ảnh trước/sau vẽ landmark: `ket-qua/issue/2A202603079/I-032.png` đến `I-037.png`. Các ảnh này là ảnh mô phỏng gốc đặt cạnh ảnh có lớp landmark, có số frame. Biểu đồ EAR của cab_1003 và cab_1004 cũng nằm trong cùng thư mục.

Sáu issue đã được thêm vào issue list chung và có bản riêng `ket-qua/2A202603079/issue_TODO45.csv`. Người xử lý được gán theo phân công; cột ghi chú nêu rõ trợ lý AI đối chiếu ảnh/dữ liệu và đang chờ kiểm chéo. Không xác nhận thay sinh viên hoặc người kiểm chéo.

## Điều rút ra

Ca cần giải thích khi kiểm chéo là I-032 và I-033: cùng mã `ear_vs_nhan` nhưng cần sửa khác chỗ. Ở I-032, mắt thực sự mở, điểm mắt trái bị ép thấp do lóa kính; ở I-033, mắt nhắm thật nhưng nhãn `eye` ghi `open`. Vì vậy EAR là dấu hiệu yêu cầu kiểm tra, không đủ để tự sửa nhãn hàng loạt.

Kiểm cấu trúc cũng phải phân biệt skeleton không có dòng nào với skeleton có điểm Outside. Chỉ kiểm số điểm nhỏ hơn 50 sẽ không mô tả đúng các trường hợp này; Point ID bị lặp cũng phải kiểm theo group và từng frame.

## Kết quả tích hợp main

- Giữ toàn bộ cập nhật của đồng đội trên main tại `516ace1`, bao gồm TODO-3 và TODO-6; các hàm ngoài TODO-4/5 được đối chiếu AST để bảo đảm không bị đổi khi ghép.
- Chạy bộ test sau tích hợp: **35/35 đạt**. Log: `ket-qua/2A202603079/kiem_thu_tich_hop.txt`.
- Toàn bộ script trên lô luyện sau tích hợp: **precision 92.3%, recall 92.3%**, 36 cờ; xem `report_tich_hop_CAB-L01.csv` và `cham_tich_hop.txt`.
- Report CAB-B01 sau tích hợp có **51 cờ**, giữ toàn bộ 45 cờ đã có trên main và thêm 6 cờ TODO-4/5.
- Mã issue của Mạnh được chuyển từ I-019–I-024 sang **I-032–I-037**, vì các mã cũ đã được đồng đội dùng trên main. Giữ nguyên 31 issue của đồng đội; tổng 37 issue, không trùng ID. Tên và tiêu đề ảnh cũng đã cập nhật theo ID mới.
- Báo cáo vẫn là bản nháp chờ sinh viên đọc lại và Lê Tuấn Khôi kiểm chéo; chưa ghi nhận việc kiểm chéo đã hoàn tất.

## Giới hạn và bàn giao

- Phạm Đức Mạnh cần đọc code, chạy lại nếu có chỉnh sửa và bổ sung điều bản thân rút ra. Lê Tuấn Khôi cần kiểm chéo trước khi nhóm chốt.
- Ảnh bằng chứng đối chiếu một frame đại diện của mỗi cờ; cần xem toàn đoạn và ranh giới trước khi sửa nhãn. Dữ liệu đầu vào đã được giữ nguyên.
- TODO-4/5 không kiểm box lỏng, nhảy điểm, vị trí ngoài hộp hoặc mọi loại sai hình học; các quy tắc mở rộng thuộc phạm vi khác.
- Ô 5 tự chấm cần được chính sinh viên điền và nộp riêng qua LMS; không có điểm tự chấm do AI điền thay.
- Bàn giao qua nhánh `2A202603079-ear-landmark` theo yêu cầu của sinh viên; chờ Lê Tuấn Khôi kiểm chéo và Nguyễn Viết Quang tích hợp.
