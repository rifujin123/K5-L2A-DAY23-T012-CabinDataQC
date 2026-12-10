# Báo cáo cá nhân · Day 23

- MSSV: 2A202603056
- Họ và tên: Nguyễn Viết Quang
- Nhóm: T012 · K5 · L2A
- Phần việc: TODO-7 — kiểm tra pose Bài 4 và tích hợp script.
- Người kiểm chéo: Bùi Thị Thường.

## Phần việc và bằng chứng

### TODO-7 — kiểm tra pose 17 điểm

Trong `src/kiem_cabin.py`, hàm `todo7_bai4_pose` quét annotation `person` và ghi cờ theo `image_id`, `ann=<person_ann_id>` cho bốn loại vấn đề:

- Person không có dòng pose.
- Một điểm vừa `occluded=1` vừa `outside=1`.
- Dưới 6 điểm Visible mà thiếu `scope=UNCERTAIN_SCOPE`. Visible được tính khi có `x/y`, `occluded=0`, `outside=0`.
- Vai hoặc hông đảo trái/phải theo ảnh. Theo quy ước của `cabin_chuan.py`, pose đúng có `x(7)<x(6)` và `x(13)<x(12)`; hàm báo khi thứ tự bị đảo. Cổ tay không được kiểm tra vì tay khoanh có thể giao nhau hợp lệ.

### Kiểm thử và lô luyện

`tests/test_todo7.py` kiểm tra bốn lỗi, một ca hợp lệ có cổ tay giao nhau, và hồi quy trên `CAB-L01`. Sau khi tích hợp TODO-4/5/6, toàn bộ bộ kiểm thử đạt **41/41**.

Trên `luyen/CAB-L01`, TODO-7 bắt đúng hai lỗi trong đáp án: `CAB-L01-023` (ảnh 10, `ann=54`, đảo trái/phải) và `CAB-L01-025` (ảnh 12, `ann=69`, thiếu scope). Các cờ TODO-7 khớp **2/2** lỗi pose trong đáp án.

Toàn script sau tích hợp sinh 38 cờ, trong đó 26 cờ riêng biệt trúng đáp án, 10 cờ trùng và 2 cờ nhầm. Precision bắt buộc là **92,9%**, recall bắt buộc **100% (26/26)**, đạt **40/40 điểm bắt buộc**. Hai cờ nhầm là `thieu_mat_na` của TODO-6, không phải cờ TODO-7.

### Cờ pose trên CAB-B01

Quang đã review bốn cờ TODO-7 trong `ket-qua/report_CAB-B01.csv`; kết quả và hướng sửa được ghi thành `I-038`–`I-041` trong `ket-qua/issue_list.csv`:

| Ảnh | Annotation | Cờ | Nội dung |
|---:|---|---|---|
| 23 | `ann=160` | `pose_dao_lr` | Review xác nhận toàn bộ cặp điểm đối xứng bị đảo; cần đổi lại Point ID theo ảnh. |
| 26 | `ann=180` | `pose_occ_out` | Ghế che gối 14/15; point 14 giữ `occluded=1`, đổi `outside=0`; point 15 đã đúng trạng thái. |
| 28 | `ann=194` | `pose_thieu_scope` | Năm mốc 1–5 đều Visible, tổng Visible là 5; pose có thể đúng nhưng vẫn cần `UNCERTAIN_SCOPE`. |
| 31 | `ann=206` | `thieu_pose` | Review xác nhận person cần có pose 17 điểm. |

Các kết quả đã được ghi vào issue list; nhãn gốc được giữ nguyên theo yêu cầu QC. Với ann=194, hướng xử lý đã chốt là đặt scope=UNCERTAIN_SCOPE vì tổng Visible là 5, thấp hơn ngưỡng 6, dù cả năm mốc 1–5 đều Visible. I-040 ghi rõ đề xuất sửa nhãn sau bước QC.

### Phát hiện pose khi kiểm mẫu ngoài cờ

Khi kiểm thêm ảnh oms_0003 và oms_0007 theo phản hồi review, phát hiện ba nhóm trạng thái che khuất bị gán sai và ghi thành I-042–I-044:

| Ảnh | Annotation | Điểm | Nhãn hiện tại | Kết quả review |
|---:|---|---|---|---|
| 3 | ann=18 (S4) | 14, 15 | occluded=1 | Hai điểm Visible; đổi occluded thành 0 |
| 7 | ann=41 (child) | 14, 15 | occluded=1 | Hai điểm Visible; đổi occluded thành 0 |
| 7 | ann=38 (adult) | 12, 13 | occluded=0 | Hai điểm bị em bé che; đổi occluded thành 1 |
| 8 | ann=48 (adult, S3) | 14, 15 | occluded=1 | Hai điểm Visible; đổi occluded thành 0 |

Đây là lỗi checker bỏ sót khi lấy mẫu ngoài cờ, không phải dạng lỗi TODO-7 hiện kiểm tra được từ pose_points.csv. Ảnh oms_0008 ann=48, point 14–15 đã được ghi thành I-047.

## Kết luận

Phần code, kiểm thử và review bốn cờ TODO-7 trên CAB-B01 đã hoàn tất. Trên lô luyện, hàm phát hiện đúng cả hai lỗi pose trong đáp án, đồng thời ca hợp lệ có cổ tay giao nhau không bị gắn cờ. Kiểm mẫu ngoài cờ phát hiện thêm bốn nhóm lỗi trạng thái pose; các hướng xử lý đã được ghi vào issue list. Nhãn nguồn vẫn được giữ nguyên trong gói QC.

## Điều rút ra

Quy ước trái/phải phải dựa trên phía ảnh: điểm L lẻ nằm bên trái ảnh, vì vậy `x(L)<x(R)` là thứ tự đúng. Một cờ tự động là yêu cầu kiểm tra; các cờ CAB-B01 cần đối chiếu nhãn và ảnh trước khi ghi kết luận và hướng xử lý.
