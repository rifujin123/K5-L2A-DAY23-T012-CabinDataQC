# Kiểm chéo TODO-7 (Pose) — Bùi Thị Thường (`2A202603136`)

- **Người được kiểm chéo:** Nguyễn Viết Quang (`2A202603056`).
- **Phiên bản kiểm:** [`84431eb`](https://github.com/rifujin123/K5-L2A-DAY23-T012-CabinDataQC/commit/84431eb) trên `main`, sau khi ghép [PR #8](https://github.com/rifujin123/K5-L2A-DAY23-T012-CabinDataQC/pull/8) của Quang. Đây là phiên bản đã dùng để sinh report kiểm chéo CAB-B01.
- **Phạm vi:** kiểm bốn cờ TODO-7 trên lô CAB-B01 và ghi nhận thêm các ca từ rà ảnh thủ công trong CVAT; không đánh giá toàn bộ mã nguồn hay toàn bộ ảnh không có cờ pose.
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

## 3. Các ca phát hiện khi rà tay ngoài các cờ TODO-7

### Nhóm phát hiện: trạng thái che khuất của điểm pose

Trong lượt rà tuần tự đến ảnh 14/40, ghi nhận cùng một nhóm vấn đề ở 10 ảnh dưới đây. Các ca đối chiếu riêng ở ảnh sau được ghi tách biệt; không ngoại suy sang các ảnh chưa rà.

| Nhóm | Ảnh | Kết quả rà tay |
| --- | --- | --- |
| Đang gán Occluded, nhưng điểm có thể vẫn nhìn thấy | 03, 05, 07, 11, 14 | Gối 14–15 tại S4 (ảnh 03, 05, 11, 14) và ở trẻ tại S3 (ảnh 07). Mức xác nhận từng ca ghi ở bằng chứng bên dưới. |
| Đang gán Visible, nhưng điểm bị che theo nhận xét kiểm tay | 07, 11, 12, 13, 14 | Hông ở ảnh 07 và 11; vai và hông ở các ghế được rà trong ảnh 12–14. |
| Đang gán Visible, cần đối chiếu ảnh nền | 08, 09, 10 | Vai ở đầu dây chéo và hông sát dây ngang. Lớp phủ dây giúp định vị, chưa đủ để kết luận. |

Khi rà dây và pose, người kiểm ghi nhận **dây ngang che cả cặp hông 12–13**, còn **dây chéo chỉ che một điểm vai** ở đầu dây (6 hoặc 7, tùy ghế). Đây là giới hạn của kiểm tự động: `pose_occ_out` kiểm xung đột giữa hai cờ, không kiểm điểm có thực sự bị che trên ảnh. Kết quả **4/4 cờ TODO-7 đã kiểm đúng** vẫn tách riêng với các phát hiện trên.

<details>
<summary>Bằng chứng theo ảnh: ghế, ID COCO và tọa độ</summary>

**Ảnh 03, `ann=18`**, người ở vị trí S4 trên ảnh: bảng pose gốc ghi điểm 14 tại `(675.8; 363.4)` và điểm 15 tại `(603.5; 361.7)` đều có `occluded=1`, `outside=0`. Khi xem CVAT, người kiểm nhận thấy hai điểm vẫn nhìn thấy và đề xuất rà lại để đổi sang Visible nếu xác nhận trên ảnh nền. Phát hiện này đã được báo cho Quang.

**Ảnh 05, `ann=31`**, người ở S4: điểm 14 tại `(679.3; 359.7)` và điểm 15 tại `(604.5; 362.6)` cũng đều có `occluded=1`, `outside=0` trong bảng pose gốc. Khi xem CVAT, người kiểm nhận thấy cả hai điểm có vẻ vẫn nhìn thấy; đề xuất đối chiếu ảnh nền và đổi sang Visible nếu xác nhận.

Report ở phiên bản kiểm chỉ có cờ `trung_ghe` cho ảnh 03 và không có dòng cho ảnh 05; cả hai ảnh đều không có cờ pose. Quy tắc `pose_occ_out` bắt mâu thuẫn `occluded=1` và `outside=1` trên cùng một điểm, không xác định điểm mang nhãn Occluded có thật sự bị che trên ảnh hay không. Đây là giới hạn độ phủ của kiểm tự động, không phải lỗi triển khai của quy tắc đó.

**Ảnh 07, S3, trẻ `ann=41`:** điểm gối 14 tại `(993.8; 313.1)` và điểm 15 tại `(945.2; 313.3)` đều có `occluded=1`, `outside=0` trong CSV. Sau khi ẩn lớp nhãn và xem [ảnh gốc](../../lo/CAB-B01/oms/anh/oms_0007.jpg), người kiểm thấy hai gối của trẻ vẫn nhìn được và nằm trước dây ngang. Đề xuất giữ tọa độ và đổi hai điểm sang Visible (`occluded=0`, `outside=0`).

**Ảnh 07, S3, người lớn `ann=38`:** hông 12 tại `(997.2; 316.6)` và hông 13 tại `(923.2; 317.8)` đều đang ghi Visible (`occluded=0`, `outside=0`). Tại tọa độ đã gán, người kiểm nhận định hai điểm bị dây ngang che trên ảnh nền. Checker không phát cờ pose cho ảnh này; đây là nhận xét kiểm tay về trạng thái che khuất, không phải trường hợp `pose_occ_out`.

**Ảnh 08, S1/S2/S3 — nghi cần rà trạng thái che khuất:** các mũi tên ban đầu chỉ vùng hông sát dây ngang. Khi rà thêm, đối chiếu cả điểm vai ở đầu dây chéo. Các điểm dưới đây đều đang Visible (`occluded=0`, `outside=0`):

| Ghế | ID COCO người | Vai ở đầu dây chéo (x; y) | Hông 12 (x; y) | Hông 13 (x; y) |
| --- | --- | --- | --- | --- |
| S1 | `ann=42` | 6: (1060.2; 512.3) | (1029.2; 697.3) | (918.0; 698.8) |
| S2 | `ann=45` | 7: (217.1; 515.3) | (360.6; 702.0) | (247.8; 700.9) |
| S3 | `ann=48` | 6: (1013.2; 204.1) | (993.2; 316.9) | (925.8; 318.1) |

Report chạy lại không có cờ pose cho ảnh 08. Ảnh CVAT có lớp phủ chỉ giúp định vị; cần ẩn lớp nhãn và đối chiếu [ảnh gốc](../../lo/CAB-B01/oms/anh/oms_0008.jpg) để xác định từng điểm thực sự bị che.

**Ảnh 09, S1/S2 — nghi cần rà trạng thái che khuất ở vai và hông:** tương tự ảnh 08, các mũi tên trong CVAT chỉ vùng điểm hông sát dây ngang và thêm một điểm vai ở đầu dây chéo của mỗi người. Các điểm sau đều có `occluded=0`, `outside=0` trong CSV:

| Ghế | ID COCO người | Vai được chỉ (x; y) | Hông 12 (x; y) | Hông 13 (x; y) |
| --- | --- | --- | --- | --- |
| S1 | `ann=51` | 6: (1064.2; 513.3) | (1034.1; 699.8) | (918.4; 696.9) |
| S2 | `ann=54` | 7: (220.2; 512.9) | (358.8; 704.1) | (246.9; 699.8) |

Report chỉ có cờ OMS cơ bản `tre_ghe_lai` cho ảnh 09, không có cờ pose. Cần đối chiếu [ảnh gốc](../../lo/CAB-B01/oms/anh/oms_0009.jpg) để phân biệt điểm thực sự bị che với điểm chỉ chạm biên hoặc trùng lớp phủ dây; không chốt trạng thái chỉ từ overlay.

**Ảnh 10, S1/S2/S5 — rà trạng thái che khuất ở vai và hông:** mỗi pose có một điểm vai ở đầu dây chéo và cả cặp hông 12–13 nằm dọc dây ngang. Các điểm này đều đang ghi Visible (`occluded=0`, `outside=0`):

| Ghế | ID COCO người | Vai ở đầu dây chéo (x; y) | Hông 12 (x; y) | Hông 13 (x; y) |
| --- | --- | --- | --- | --- |
| S1 | `ann=57` | 6: (1061.2; 515.4) | (1028.5; 699.9) | (918.6; 699.2) |
| S2 | `ann=60` | 7: (220.7; 514.3) | (362.1; 699.4) | (249.7; 699.2) |
| S5 | `ann=64` | 7: (267.0; 202.5) | (353.9; 319.9) | (283.9; 314.8) |

Report chạy lại không có cờ pose cho ảnh này. Đối chiếu [ảnh gốc](../../lo/CAB-B01/oms/anh/oms_0010.jpg) để xác định từng điểm thật sự bị che hay chỉ nằm sát biên dây trên overlay.

**Ảnh 11 — rà tay theo hai chiều:** người kiểm ghi nhận gối 14–15 của người ở S4 (`ann=76`) vẫn nhìn thấy, nhưng CSV ghi `occluded=1`, `outside=0`: điểm 14 tại `(675.6; 362.1)`, điểm 15 tại `(604.3; 362.7)`. Ngược lại, theo nhận xét rà tay, dây ngang che hông 12–13 ở cả năm người, nhưng CSV ghi các điểm này là Visible (`occluded=0`, `outside=0`):

| Ghế | ID COCO người | Hông 12 (x; y) | Hông 13 (x; y) |
| --- | --- | --- | --- |
| S1 | `ann=67` | (1031.6; 701.0) | (920.3; 699.2) |
| S2 | `ann=70` | (360.1; 701.2) | (249.2; 701.2) |
| S3 | `ann=73` | (991.9; 317.0) | (923.4; 318.3) |
| S4 | `ann=76` | (676.7; 319.6) | (605.0; 318.3) |
| S5 | `ann=79` | (355.4; 315.2) | (287.2; 317.2) |

Report chạy lại không có cờ pose cho [ảnh 11](../../lo/CAB-B01/oms/anh/oms_0011.jpg). Ghi nhận trên tọa độ đã gán, không chỉnh nhãn gốc.

**Ảnh 12–14 — bổ sung vai và hông theo kết quả rà tay:** các điểm dưới đây đang ghi Visible (`occluded=0`, `outside=0`). Theo kết quả rà tay, ở các pose liệt kê, dây ngang che cả hai điểm hông 12–13 và dây chéo che một điểm vai ở đầu dây. Các điểm này được đề xuất đổi sang Occluded.

| Ảnh | Ghế | ID COCO người | Vai (x; y) | Hông 12 (x; y) | Hông 13 (x; y) |
| --- | --- | --- | --- | --- | --- |
| [12](../../lo/CAB-B01/oms/anh/oms_0012.jpg) | S1 | `ann=82` | 6: (1061.7; 515.6) | (1030.4; 700.3) | (919.7; 699.9) |
| 12 | S2 | `ann=85` | 7: (216.3; 515.9) | (360.5; 704.3) | (247.6; 699.1) |
| [13](../../lo/CAB-B01/oms/anh/oms_0013.jpg) | S1 | `ann=88` | 6: (1061.4; 515.9) | (1031.4; 698.2) | (919.0; 699.1) |
| 13 | S3 | `ann=92` | 6: (1013.9; 201.4) | (994.2; 317.3) | (924.4; 319.3) |
| 13 | S5 | `ann=95` | 7: (266.0; 204.0) | (356.2; 317.7) | (285.3; 319.0) |
| [14](../../lo/CAB-B01/oms/anh/oms_0014.jpg) | S1 | `ann=98` | 6: (1061.7; 511.0) | (1031.8; 698.3) | (916.6; 699.0) |

Riêng ảnh 14, mũi tên ở S1 minh họa vị trí vai 6 và một đầu dây ngang; nhận xét về dây ngang áp dụng cho **cả hông 12 và 13**. Ở **S4 (`ann=102`)**, người kiểm thấy gối 14 tại `(661.8; 350.2)` và gối 15 tại `(617.8; 348.1)` vẫn nhìn thấy, nhưng cả hai đang mang `occluded=1`, `outside=0`.

</details>

### Ca riêng: thiếu cả box người và pose

**[Ảnh 36](../../lo/CAB-B01/oms/anh/oms_0036.jpg), S3:** ảnh nền cho thấy trẻ trong ghế trẻ em, nhưng COCO chỉ có `child_seat` (`ann=237`, bbox `(916.6; 175.4; 86.8; 155.0)`), không có box `person` cho trẻ. CSV pose của ảnh chỉ có 17 dòng cho người ở S1 (`ann=234`), không có pose cho trẻ ở S3. Report chạy lại không có cờ pose cho ảnh này.

Đây là ca phát hiện khi rà tay nằm ngoài điều kiện `thieu_pose`: checker TODO-7 chỉ tìm pose cho các box `person` đã có. Nếu cần phân loại để bàn giao, có thể ghi là ứng viên của kiểm tra OMS nâng cao `ghe_tre_khong_tre`, không phải cờ TODO-7 đã sinh. Không dùng ID ghế trẻ em làm ID của trẻ và không sửa nhãn gốc trong lần kiểm chéo.

## 4. Bàn giao

**Ca đối chứng cho `pose_thieu_scope` — ảnh 29, S5 (`ann=198`):** giống ảnh 28 về số lượng và trạng thái điểm (5 Visible ở mốc đầu 1–5, 9 Occluded, 3 Outside), nhưng ảnh 29 đã có `scope=UNCERTAIN_SCOPE`; ảnh 28 để trống. Checker không báo thiếu scope ở ảnh 29 là đúng. Kiểm tra này chỉ xác nhận thuộc tính scope, không kết luận mọi trạng thái điểm trong pose đều đúng.

Bùi Thị Thường đã trao đổi kết quả bốn ca với Nguyễn Viết Quang trong nhóm, kèm ảnh CVAT minh họa ca 23. Với ảnh 23, có **năm cặp thân người** bị đảo (6/7, 8/9, 10/11, 12/13, 14/15), cộng **hai cặp ở đầu** (2/3, 4/5), tổng cộng bảy cặp Visible. Cờ vai/hông không sai; khi rà nhãn nên kiểm toàn bộ skeleton này.

Kết luận 4/4 chỉ áp dụng cho các cờ đã kiểm; các ca ở ảnh 03, 05 và 07–14 cho thấy vẫn cần rà mẫu ảnh không có cờ pose.
