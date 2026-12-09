# Plan công việc — Nguyễn Viết Quang (2A202603056)

## Trạng thái hiện tại trong repo

| Task | Người phụ trách / đã có chưa | Quang cần làm |
|---|---|---|
| TODO-1/2, issue hồ sơ `I-001`–`I-018` | Giang — **đã làm** | Chỉ rà lại nếu report cuối phát sinh khác biệt. |
| TODO-3, issue DMS `I-019`–`I-023` | Khôi — **đã làm**; báo cáo cá nhân còn bản nháp | Nhờ Khôi cập nhật sau khi có kết quả tích hợp cuối. |
| TODO-4/5 | Mạnh — đã tích hợp từ `main`; code, test và báo cáo có trong repo | Đã chạy chung trong bộ test tích hợp; các issue DMS `I-032`–`I-037` đã có. |
| TODO-6, xác nhận cờ OMS cao | Thường — đã tích hợp từ `main`; báo cáo và issue `I-024`–`I-031` có trong repo | Hai cờ nhầm `thieu_mat_na` còn thấy trên CAB-L01; chờ review/hiệu chỉnh quy tắc nếu cần. |
| TODO-7 pose | Quang — code, test, báo cáo cá nhân và review 4 cờ CAB-B01 đã có; CAB-L01 khớp `ann=54/69` | Còn chờ Thường xác nhận cách hiểu chung của “mốc đầu 1–5”; các nhãn CVAT đã có issue và hướng sửa. |
| Report CAB-B01 / issue list | Report có 55 cờ (29 hồ sơ, 14 DMS, 12 OMS); issue list có 41 mục | Cần áp dụng các sửa nhãn trong CVAT, chạy lại checker và chốt mẫu kiểm trước báo cáo nhóm. |
| Báo cáo nhóm / cá nhân | Báo cáo cá nhân Quang đã tạo và push; Ô 4 nhóm vẫn là mẫu trống | Sau khi có kết quả QC, Quang điền Ô 4 và thống nhất Release/Hold/Rework với nhóm. |

## Quang làm ngay

- [x] **Viết code TODO-7** trong `src/kiem_cabin.py`: phát hiện pose vắng, điểm vừa `occluded=1` vừa `outside=1`, thiếu `scope=UNCERTAIN_SCOPE` khi dưới 6 điểm Visible (`x/y` có, `occluded=0`, `outside=0`), và đảo trái/phải ở vai/hông. Theo quy ước trong `cabin_chuan.py`, pose đúng có `x(7)<x(6)` và `x(13)<x(12)`, nên báo đảo khi dấu bị ngược. Không kiểm trái/phải cổ tay. Cờ ghi theo `image_id` và `ann=<person_ann_id>`.
- [x] **Viết test TODO-7** cho 4 lỗi và ca hợp lệ; đối chiếu đáp án CAB-L01: `CAB-L01-023` (`ann=54`, pose đảo L/R), `CAB-L01-025` (`ann=69`, thiếu scope). Cả 41 test trong repo đều đạt sau tích hợp TODO-4/5/6.
- [ ] **Xác nhận với Thường** cách hiểu chung điều kiện “mốc đầu 1–5”; với `ann=194`, cả năm mốc 1–5 đều Visible nên theo ngưỡng <6 cần `UNCERTAIN_SCOPE`.
- [x] **Review 3 cờ OMS hiện có**: ảnh 3 (`trung_ghe`) — `ann=18` gán S5 nhưng đúng là S4; ảnh 9 (`tre_ghe_lai`) — `ann=51` child gán S1, cờ đúng; ảnh 12 (`thieu_thuoc_tinh`) — `ann=85` thiếu `belt=fastened`. Đã ghi thành `I-024`–`I-026` trong issue list.
- [ ] **Nhờ Thường kiểm chéo** cách hiểu chung “mốc đầu 1–5”. Quang đã review 4 cờ pose CAB-B01; các issue `I-038`–`I-041` đã ghi nhận kết quả và hướng sửa.
- [x] **Nhận phần còn thiếu:** TODO-4/5 của Mạnh và TODO-6 của Thường đã được tích hợp từ `main` cùng test/báo cáo trong repo.

## Sau khi nhận đủ phần nhóm

- [x] Chạy test và chấm CAB-L01 sau tích hợp: **41/41 test đạt**; precision bắt buộc **92,9%**, recall **100% (26/26)**, 40/40 điểm bắt buộc. Có 2 cờ nhầm TODO-6 (`thieu_mat_na`) cần lưu ý khi review.
- [x] Sinh lại `ket-qua/report_CAB-B01.csv`: **55 cờ** (29 hồ sơ, 14 DMS, 12 OMS). Quang đã review 4 cờ pose mới và ghi thành `I-038`–`I-041`; chưa sửa nhãn gốc trong CVAT.
- [ ] Sửa trong CVAT theo `I-024`–`I-031` và `I-038`–`I-041`, xuất/cập nhật nhãn, rồi chạy lại checker và cập nhật issue list/report.
- [ ] Điền `report/team/group_report.md`: số liệu từ report cuối, cách lấy mẫu, lỗi thật/hợp lệ, mẫu ngoài cờ và giới hạn. Thống nhất quyết định Release/Hold/Rework với cả nhóm.
- [x] Tạo `report/team/2A202603056_NguyenVietQuang.md`; báo cáo cá nhân Quang đã được push. Nhắc Khôi chốt báo cáo của mình nếu bản nháp chưa được cập nhật.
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
