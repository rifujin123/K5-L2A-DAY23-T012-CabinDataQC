# Hồ sơ gói dữ liệu cabin GĐ2 — Ô 4: QC tự động (lô CAB-B01)

Người lập: Nguyễn Viết Quang (2A202603056) · Ngày: 2026-12-10 · Guideline: Day21-DMS Gán nhãn và kiểm tra · Day22-OMS và kiểm tra

## 1. Máy quét gì

| Phần | Số mục quét | Số cờ | Cờ mức cao |
|---|---:|---:|---:|
| Hồ sơ (manifest, phiếu, chia tập, ma trận) | 354 dòng manifest | 29 | 26 |
| DMS (frame, sự kiện, Bài 3) | 8 clip / 2.880 frame | 14 | 12 |
| OMS (Bài 1, 2, 4) | 40 ảnh / 264 annotation COCO / 1.632 điểm pose | 12 | 12 |
| **Tổng** |  | **55** | **50** |

Report được sinh từ nhãn gốc CAB-B01. Nhãn nguồn vẫn được giữ nguyên; các phát hiện và hướng sửa được ghi trong issue list.

## 2. Người xem gì

- Đã đối chiếu 26 cờ DMS/OMS bằng video, ảnh và overlay: 14 DMS và toàn bộ 12 cờ OMS mức cao. Có 25/26 cờ chỉ đúng lỗi cần kiểm (ước lượng precision kiểm tay 96,2%); một cờ thieu_mat_na ở ảnh 38 chỉ sai nguyên nhân — lỗi thật là seat của ann=246 bị gán S4 thay vì S3 (I-031).
- Đã rà 29 cờ hồ sơ theo các bảng nguồn; 18 issue hồ sơ gộp các trường hợp cùng nguyên nhân. Các hướng xử lý và bằng chứng nằm ở I-001–I-018. DMS được ghi tại I-019–I-023, I-032–I-037, I-045–I-046; OMS được ghi tại I-024–I-031, I-038–I-044.
- Mẫu kiểm pose ngoài cờ TODO-7: xem oms_0003, oms_0007, oms_0008. Ảnh 3 đã có cờ Bài 1 nhưng pose ann=18 không bị TODO-7 gắn cờ; ảnh 7 và 8 không có cờ OMS trong report. Ở ảnh 3 và 7 phát hiện ba nhóm trạng thái pose Visible/Occluded bị gán sai (I-042–I-044). Có thêm báo cáo một lỗi ở ảnh 8; chưa xác định được annotation/điểm cụ thể để ghi issue.
- Mẫu ngoài cờ được chọn theo ảnh, không phải mẫu ngẫu nhiên. Ba nhóm sai trên hai ảnh cho thấy checker có thể bỏ sót lỗi pose nhìn thấy bằng mắt; không dùng mẫu nhỏ này để suy ra recall toàn lô.

## 3. Rủi ro đã biết

- Checker TODO-7 kiểm tra cấu trúc pose, scope và thứ tự trái/phải; checker không xác định được điểm nào thực sự nhìn thấy trong pixel ảnh. Cần kiểm tay trạng thái Visible/Occluded, vị trí điểm và nhãn seat.
- Cờ thieu_mat_na có thể bị kéo theo nhãn seat sai như ảnh 38. Sửa nhãn seat sau khi review rồi mới đánh giá mặt nạ.
- Một số cờ DMS có thể cùng nguyên nhân gốc, ví dụ I-019 và I-020. Tỷ lệ 25/26 ở trên là tỷ lệ cờ DMS/OMS được người kiểm xác nhận đúng hướng xử lý, không phải precision chính thức trên đáp án chuẩn.

## 4. Quyết định lô: Release / Hold / Rework

- **Đề xuất: Hold**, chờ nhóm thống nhất.
- Lý do: còn lỗi đồng ý và thông tin định danh cần xử lý trước khi phát hành (I-001–I-011), rò rỉ người và synthetic trong test (I-012–I-015), cùng lỗi nhãn DMS/OMS đã ghi trong issue list. Chỉ số lô luyện đạt mục tiêu không thay thế việc xử lý các lỗi của CAB-B01.
- Trước khi gửi khách: xử lý các issue theo phân công; xác nhận chi tiết phát hiện ảnh 8; chạy lại QC trên bản dữ liệu sau remediation và soát report/issue list mới. Việc sửa dữ liệu nguồn cần do nhóm phụ trách nhãn thực hiện.
