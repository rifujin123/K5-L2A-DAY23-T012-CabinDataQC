# Kiểm chéo TODO-7 (Pose) — Bùi Thị Thường (`2A202603136`)

- **Người được kiểm chéo:** Nguyễn Viết Quang (`2A202603056`).
- **Phiên bản kiểm:** [`84431eb`](https://github.com/rifujin123/K5-L2A-DAY23-T012-CabinDataQC/commit/84431eb) trên `main`, sau khi ghép [PR #8](https://github.com/rifujin123/K5-L2A-DAY23-T012-CabinDataQC/pull/8) của Quang. Đây là phiên bản đã dùng để sinh report kiểm chéo CAB-B01.
- **Phạm vi:** kiểm kết quả chạy TODO-7 trên lô CAB-B01, đối chiếu ảnh trong CVAT và dữ liệu gốc; chưa đánh giá mã nguồn hoặc độ phủ trên các ảnh không có cờ.
- **Căn cứ:** [mã quy tắc QC](../../docs/ma-quy-tac.md), [bảng điểm pose gốc](../../lo/CAB-B01/oms/pose_points.csv) và report chạy lại cục bộ.

## 1. Kết quả kiểm chéo

Checker báo bốn cờ OMS mức `cao` cho Bài 4. Kiểm chéo xác nhận cả bốn cờ trên các ca đã xem. Riêng ảnh 23, cờ đúng nhưng phần chi tiết chỉ liệt kê hai cặp dùng để kích hoạt quy tắc, không mô tả hết phạm vi đảo trên skeleton.

| Ảnh | ID COCO | Cờ | Kết luận kiểm chéo |
| --- | --- | --- | --- |
| 23 | `ann=160` | `pose_dao_lr` | **Đã xác nhận.** Skeleton của người ở S2 bị đảo trái/phải theo ảnh ở cả bảy cặp Visible. |
| 26 | `ann=180` | `pose_occ_out` | **Đã xác nhận.** Dòng điểm 14 tại `(995.0; 363.7)` có cả `occluded=1` và `outside=1`. |
| 28 | `ann=194` | `pose_thieu_scope` | **Đã xác nhận.** Chỉ năm điểm đầu 1–5 là Visible, trường `scope` trống thay vì `UNCERTAIN_SCOPE`. |
| 31 | `ann=206` | `thieu_pose` | **Đã xác nhận.** COCO có box `person` ở S3, bbox `(885.0; 131.0; 151.9; 193.6)`, nhưng CSV không có dòng nào cho ảnh 31 và người 206. |

## 2. Bằng chứng ảnh 23

Đối chiếu skeleton trên [ảnh OMS 23](../../lo/CAB-B01/oms/anh/oms_0023.jpg) trong CVAT với tọa độ `x` trong bảng pose. Theo quy ước, điểm lẻ phải ở bên trái ảnh so với điểm chẵn ở cặp vai và hông:

| Cặp | Điểm lẻ | Điểm chẵn | Nhận xét |
| --- | --- | --- | --- |
| Vai 7/6 | `x(7)=391.1` | `x(6)=219.1` | Điểm 7 nằm bên phải điểm 6. |
| Hông 13/12 | `x(13)=359.5` | `x(12)=247.9` | Điểm 13 nằm bên phải điểm 12. |

Các cặp 2/3, 4/5, 8/9, 10/11 và 14/15 cũng có điểm lẻ ở bên phải trên skeleton này. Cặp 16/17 đều Outside và không có tọa độ nên không đánh giá. Vai và hông là bằng chứng chính; không dùng thứ tự cổ tay để kết luận độc lập vì người có thể khoanh tay.

**Đề xuất:** rà và sửa ID trái/phải cho các cặp Visible bị đảo của `ann=160`. Giữ nguyên dữ liệu gốc trong lần kiểm chéo.

## 3. Bàn giao

Bùi Thị Thường đã trao đổi kết quả bốn ca với Nguyễn Viết Quang trong nhóm, kèm ảnh CVAT minh họa ca 23. Với ảnh 23, có **năm cặp thân người** bị đảo (6/7, 8/9, 10/11, 12/13, 14/15), cộng **hai cặp ở đầu** (2/3, 4/5), tổng cộng bảy cặp Visible. Cờ vai/hông không sai; khi rà nhãn nên kiểm toàn bộ skeleton này.

Kết luận 4/4 chỉ áp dụng cho các cờ đã kiểm, không khẳng định checker không bỏ sót lỗi ở các ảnh không có cờ.
