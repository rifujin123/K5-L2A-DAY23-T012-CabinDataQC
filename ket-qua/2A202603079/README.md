# Kết quả TODO-4/5 · 2A202603079 · Phạm Đức Mạnh

Nhánh: `2A202603079-ear-landmark`. Người kiểm chéo theo `TEAM.md`: Lê Tuấn Khôi (chưa kiểm chéo).

Đã triển khai hai hàm trong `src/kiem_cabin.py` và thêm `tests/test_ear_landmark_qc.py`. Kết quả cục bộ: 26/26 test đạt; trên CAB-L01, riêng TODO-4/5 bắt đúng 4/4 lỗi liên quan và có 0 cờ nhầm. Trên CAB-B01 tạo 6 cờ, được đối chiếu dữ liệu và ảnh mô phỏng đại diện bằng trợ lý AI.

## Tệp kết quả

| Tệp | Nội dung |
|---|---|
| `report_CAB-L01.csv` | Bản lưu 28 cờ trước tích hợp main tại commit e880f9c |
| `cham_luyen.txt` | Kết quả CLI grader: precision 100%, recall 76,9% cho toàn script |
| `report_TODO45_CAB-L01.csv` | 4 cờ riêng TODO-4/5 trên lô luyện |
| `report_TODO45_CAB-B01.csv` | 6 cờ riêng TODO-4/5 trên CAB-B01 |
| `ket_qua_kiem_thu.json` | Số liệu kiểm thử, phạm vi và trạng thái kiểm chéo |
| `bang_chung.json` | Clip, đoạn, frame mẫu, tọa độ ảnh cắt và đường dẫn bằng chứng |
| `issue_TODO45.csv` | Sáu issue I-032 đến I-037, cũng đã thêm vào issue list chung |

Ảnh nằm ở `ket-qua/issue/2A202603079/`. Báo cáo cá nhân là bản nháp trong `report/team/2A202603079_PhamDucManh.md`.

## Chạy lại từ thư mục gốc repo

```powershell
python -B -m unittest discover -s tests -v
python src/kiem_cabin.py luyen/CAB-L01 --out ket-qua/2A202603079/report_tich_hop_CAB-L01.csv
python src/cham_report.py ket-qua/2A202603079/report_tich_hop_CAB-L01.csv luyen/dap_an_CAB-L01.csv
python src/kiem_cabin.py lo/CAB-B01 --out ket-qua/report_CAB-B01.csv
python src/xem.py ear lo/CAB-B01 cab_1003
python src/xem.py dms lo/CAB-B01 cab_1003 162
python src/xem.py dms lo/CAB-B01 cab_1004 100
```

Nếu dùng môi trường riêng, thay `python` bằng Python của môi trường đó.

## Bàn giao

- Phạm Đức Mạnh đọc, tự giải thích code và kiểm lại bản nháp báo cáo.
- Lê Tuấn Khôi kiểm chéo sáu issue, chú ý I-032 cần sửa landmark còn I-033 cần sửa nhãn eye.
- Đã ghép TODO-3 và TODO-6 trên main; nhóm còn cần hoàn thiện TODO-7 và chốt report cuối. Các bước kiểm chéo và chốt hồ sơ nhóm do thành viên phụ trách thực hiện.
- Tự điền Ô 5 và nộp riêng LMS. Nhánh bàn giao trên GitHub: `2A202603079-ear-landmark`.

## Tích hợp main

Giữ nguyên cập nhật main `516ace1` và 31 issue của đồng đội. Đổi 6 issue của Mạnh sang I-032–I-037 để tránh trùng ID; tổng 37 issue. Sau ghép: **35/35 test đạt**, precision bắt buộc **92.3%**, recall **92.3%** trên lô luyện. CAB-B01 có 51 cờ.

Kết quả mới: `report_tich_hop_CAB-L01.csv`, `cham_tich_hop.txt`, `kiem_thu_tich_hop.txt`. Các số liệu 26 test / 28 cờ ở phần đầu là kết quả trước tích hợp tại commit e880f9c.
