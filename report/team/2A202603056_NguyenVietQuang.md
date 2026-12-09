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

`ket-qua/report_CAB-B01.csv` hiện có bốn cờ TODO-7 cần kiểm tra thủ công:

| Ảnh | Annotation | Cờ | Nội dung |
|---:|---|---|---|
| 23 | `ann=160` | `pose_dao_lr` | Vai 7/6 và hông 13/12 bị đảo thứ tự trái/phải. |
| 26 | `ann=180` | `pose_occ_out` | Điểm 14 đồng thời có `occluded=1` và `outside=1`. |
| 28 | `ann=194` | `pose_thieu_scope` | Có 5 điểm Visible nhưng thiếu `UNCERTAIN_SCOPE`. |
| 31 | `ann=206` | `thieu_pose` | Person không có điểm pose. |

Đây là cờ cần người kiểm tra trong CVAT, chưa được kết luận là lỗi nhãn. Quy tắc “mốc đầu 1–5” hiện được triển khai theo cách hiểu có ít nhất một điểm Visible trong nhóm 1–5; cần Thường xác nhận trước khi chốt.

## Kết luận

Phần code và kiểm thử TODO-7 đã hoàn tất. Trên lô luyện, hàm phát hiện đúng cả hai lỗi pose trong đáp án, đồng thời ca hợp lệ có cổ tay giao nhau không bị gắn cờ. Kết luận kiểm tra CAB-B01 còn chờ người review bốn cờ pose và xác nhận cách hiểu điều kiện “mốc đầu 1–5”. Báo cáo này không đưa ra quyết định Release/Hold/Rework cho toàn lô.

## Điều rút ra

Quy ước trái/phải phải dựa trên phía ảnh: điểm L lẻ nằm bên trái ảnh, vì vậy `x(L)<x(R)` là thứ tự đúng. Một cờ tự động là yêu cầu kiểm tra; các cờ CAB-B01 cần đối chiếu nhãn và ảnh trước khi kết luận hoặc sửa trong CVAT.
