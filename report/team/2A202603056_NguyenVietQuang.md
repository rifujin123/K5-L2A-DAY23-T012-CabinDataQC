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

Các kết quả đã được ghi vào issue list; nhãn gốc chưa được sửa trong CVAT. Với `ann=194`, nên đặt `scope=UNCERTAIN_SCOPE`: scope đánh dấu độ bao phủ pose không chắc chắn khi có ít hơn 6 điểm Visible, dù năm điểm hiện có được gán đúng. Cả năm điểm 1–5 đều Visible nên ca này thỏa điều kiện hiện đang dùng. Cách hiểu chung cho ca chỉ còn các mốc khác vẫn cần Thường xác nhận.

## Kết luận

Phần code, kiểm thử và review bốn cờ TODO-7 trên CAB-B01 đã hoàn tất. Trên lô luyện, hàm phát hiện đúng cả hai lỗi pose trong đáp án, đồng thời ca hợp lệ có cổ tay giao nhau không bị gắn cờ. Các sửa nhãn trong CVAT còn chờ thực hiện; báo cáo này không đưa ra quyết định Release/Hold/Rework cho toàn lô.

## Điều rút ra

Quy ước trái/phải phải dựa trên phía ảnh: điểm L lẻ nằm bên trái ảnh, vì vậy `x(L)<x(R)` là thứ tự đúng. Một cờ tự động là yêu cầu kiểm tra; các cờ CAB-B01 cần đối chiếu nhãn và ảnh trước khi kết luận hoặc sửa trong CVAT.
