# Plan công việc — Nguyễn Viết Quang (2A202603056)

## Trạng thái hiện tại trong repo

| Task | Người phụ trách / đã có chưa | Quang cần làm |
|---|---|---|
| TODO-1/2, issue hồ sơ `I-001`–`I-018` | Giang — **đã làm** | Chỉ rà lại nếu report cuối phát sinh khác biệt. |
| TODO-3, issue DMS `I-019`–`I-023` | Khôi — **đã làm**; báo cáo cá nhân còn bản nháp | Nhờ Khôi cập nhật sau khi có kết quả tích hợp cuối. |
| TODO-4/5 | Mạnh — **chưa thấy bàn giao**, hàm còn `pass` | Chờ code, test và kết quả CAB-L01 từ Mạnh. |
| TODO-6, xác nhận cờ OMS cao | Thường — **chưa thấy bàn giao**, hàm còn `pass` | Chờ TODO-6 và xác nhận OMS; Thường cũng kiểm chéo TODO-7. |
| TODO-7 pose | Quang — code và test đã làm; CAB-L01 bắt đúng `ann=54/69` | Chờ Thường xác nhận nghĩa “mốc đầu 1–5” và kiểm chéo bằng xem ảnh. |
| Report CAB-B01 / issue list | Report hiện có 40 cờ (29 hồ sơ, 8 DMS, 3 OMS); issue list có 26 mục, gồm 3 OMS đã được review | Sau khi ghép TODO-4/5/6, sinh lại report và thêm mọi cờ OMS mới đã xác nhận. |
| Báo cáo nhóm / cá nhân | Ô 4 còn trống; mới có báo cáo Giang và Khôi (bản nháp) | Quang điền Ô 4, viết báo cáo mình, nhắc Mạnh/Thường nộp báo cáo. Mẫu Ô 5 có sẵn tại `mau/tu_cham.csv`. |

## Quang làm ngay

- [x] **Viết code TODO-7** trong `src/kiem_cabin.py`: phát hiện pose vắng, điểm vừa `occluded=1` vừa `outside=1`, thiếu `scope=UNCERTAIN_SCOPE` khi dưới 6 điểm Visible (`x/y` có, `occluded=0`, `outside=0`), và đảo trái/phải ở vai/hông. Theo quy ước trong `cabin_chuan.py`, pose đúng có `x(7)<x(6)` và `x(13)<x(12)`, nên báo đảo khi dấu bị ngược. Không kiểm trái/phải cổ tay. Cờ ghi theo `image_id` và `ann=<person_ann_id>`.
- [x] **Viết test TODO-7** cho 4 lỗi và ca hợp lệ; đối chiếu đáp án CAB-L01: `CAB-L01-023` (`ann=54`, pose đảo L/R), `CAB-L01-025` (`ann=69`, thiếu scope). Cả 29 test trong repo đều đạt.
- [ ] **Xác nhận với Thường** cách hiểu điều kiện “mốc đầu 1–5”; hiện code hiểu là có ít nhất một điểm trong nhóm 1–5 Visible.
- [x] **Review 3 cờ OMS hiện có**: ảnh 3 (`trung_ghe`) — `ann=18` gán S5 nhưng đúng là S4; ảnh 9 (`tre_ghe_lai`) — `ann=51` child gán S1, cờ đúng; ảnh 12 (`thieu_thuoc_tinh`) — `ann=85` thiếu `belt=fastened`. Đã ghi thành `I-024`–`I-026` trong issue list.
- [ ] **Nhờ Thường kiểm chéo** 3 kết quả OMS và xác nhận cách hiểu “mốc đầu 1–5”. TODO-6 có thể sinh thêm cờ nên cần review lại sau khi tích hợp.
- [ ] **Nhận phần còn thiếu:** Mạnh bàn giao TODO-4/5 và test; Thường bàn giao TODO-6, danh sách cờ OMS cao, và kiểm chéo TODO-7.

## Sau khi nhận đủ phần nhóm

- [ ] Chạy test và chấm CAB-L01 sau khi ghép đủ TODO-4/5/6; ghi precision/recall cuối. Kết quả hiện tại trước ghép đủ: precision bắt buộc 100,0%, recall 80,8% (21/26), đạt ngưỡng README recall ≥80%, precision ≥70%.
- [ ] Sinh lại `ket-qua/report_CAB-B01.csv`; đối chiếu issue list, thêm mọi cờ OMS mức cao đã xem, chọn thêm mẫu DMS/hồ sơ để đủ ít nhất 20 cờ xác nhận.
- [ ] Điền `report/team/group_report.md`: số liệu từ report cuối, cách lấy mẫu, lỗi thật/hợp lệ, mẫu ngoài cờ và giới hạn. Thống nhất quyết định Release/Hold/Rework với cả nhóm.
- [ ] Tạo `report/team/2A202603056_NguyenVietQuang.md`; nhắc Mạnh/Thường hoàn tất báo cáo cá nhân và nhờ Khôi chốt báo cáo của mình.
- [ ] Sao chép `mau/tu_cham.csv` thành `local/tu_cham_2A202603056.csv`, điền và nộp riêng trên LMS. Commit/push hồ sơ lên fork; nộp URL fork theo hạn của Coach.

## Lệnh cần chạy

```bash
# Cài một lần
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt

# Sau khi sửa TODO-7 và sau khi ghép đủ code
python -m unittest discover -s tests -v
python src/kiem_cabin.py luyen/CAB-L01 --out r_luyen.csv
python src/cham_report.py r_luyen.csv luyen/dap_an_CAB-L01.csv

# Sinh report lô chấm cuối
python src/kiem_cabin.py lo/CAB-B01 --out ket-qua/report_CAB-B01.csv
git diff --check
git status --short
```

Chỉ commit/push sau khi xem lại report, issue list và diff; không dùng đáp án CAB-L01 để chấm CAB-B01.
