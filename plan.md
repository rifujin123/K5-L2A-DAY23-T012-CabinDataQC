# Plan công việc — Nguyễn Viết Quang (2A202603056)

## Trạng thái hiện tại trong repo

| Task | Người phụ trách / đã có chưa | Quang cần làm |
|---|---|---|
| TODO-1/2, issue hồ sơ `I-001`–`I-018` | Giang — **đã làm** | Chỉ rà lại nếu report cuối phát sinh khác biệt. |
| TODO-3, issue DMS `I-019`–`I-023` | Khôi — **đã làm**; báo cáo cá nhân còn bản nháp | Nhờ Khôi cập nhật sau khi có kết quả tích hợp cuối. |
| TODO-4/5 | Mạnh — đã tích hợp từ `main`; code, test và báo cáo có trong repo | Đã chạy chung trong bộ test tích hợp; các issue DMS `I-032`–`I-037` đã có. |
| TODO-6, xác nhận cờ OMS cao | Thường — đã tích hợp từ `main`; báo cáo và issue `I-024`–`I-031` có trong repo | Hai cờ nhầm `thieu_mat_na` còn thấy trên CAB-L01; chờ review/hiệu chỉnh quy tắc nếu cần. |
| TODO-7 pose | Quang — code, test, báo cáo cá nhân; CAB-L01 khớp `ann=54/69` | Chốt `ann=194` cần `scope=UNCERTAIN_SCOPE`; ba lỗi pose ngoài cờ mới ở ảnh 3 và 7 đã ghi vào I-042–I-044. Ảnh 8 được báo có lỗi nhưng còn thiếu ann/point cụ thể. |
| Report CAB-B01 / issue list | Report gốc có 55 cờ (29 hồ sơ, 14 DMS, 12 OMS); issue list đã cập nhật đến I-046 | Nhãn nguồn được giữ nguyên trong gói QC; issue list ghi cả đề xuất xử lý và cờ bị bỏ sót từ kiểm tay. |
| Báo cáo nhóm / cá nhân | Báo cáo cá nhân Quang và Ô 4 nhóm đã điền | Ô 4 đề xuất Hold; chờ nhóm thống nhất quyết định cuối. |

## Quang làm ngay

- [x] **Viết code TODO-7** trong `src/kiem_cabin.py`: phát hiện pose vắng, điểm vừa `occluded=1` vừa `outside=1`, thiếu `scope=UNCERTAIN_SCOPE` khi dưới 6 điểm Visible (`x/y` có, `occluded=0`, `outside=0`), và đảo trái/phải ở vai/hông. Theo quy ước trong `cabin_chuan.py`, pose đúng có `x(7)<x(6)` và `x(13)<x(12)`, nên báo đảo khi dấu bị ngược. Không kiểm trái/phải cổ tay. Cờ ghi theo `image_id` và `ann=<person_ann_id>`.
- [x] **Viết test TODO-7** cho 4 lỗi và ca hợp lệ; đối chiếu đáp án CAB-L01: `CAB-L01-023` (`ann=54`, pose đảo L/R), `CAB-L01-025` (`ann=69`, thiếu scope). Cả 41 test trong repo đều đạt sau tích hợp TODO-4/5/6.
- [x] **Chốt hướng xử lý `ann=194`**: đặt `scope=UNCERTAIN_SCOPE` vì chỉ có 5 điểm Visible. Đã ghi hướng xử lý tại I-040; không cần chờ xác nhận thêm về ca này.
- [x] **Review 3 cờ OMS hiện có**: ảnh 3 (`trung_ghe`) — `ann=18` gán S5 nhưng đúng là S4; ảnh 9 (`tre_ghe_lai`) — `ann=51` child gán S1, cờ đúng; ảnh 12 (`thieu_thuoc_tinh`) — `ann=85` thiếu `belt=fastened`. Đã ghi thành `I-024`–`I-026` trong issue list.
- [x] **Rà lại pose CAB-B01**: bốn cờ tự động được ghi tại I-038–I-041; ba lỗi trạng thái che khuất tìm thấy khi kiểm mẫu ngoài cờ được ghi tại I-042–I-044.
- [ ] **Hoàn tất ghi nhận ảnh 8** sau khi có annotation và point bị bỏ sót cụ thể.
- [x] **Nhận phần còn thiếu:** TODO-4/5 của Mạnh và TODO-6 của Thường đã được tích hợp từ `main` cùng test/báo cáo trong repo.

## Sau khi nhận đủ phần nhóm

- [x] Chạy test và chấm CAB-L01 sau tích hợp: **41/41 test đạt**; precision bắt buộc **92,9%**, recall **100% (26/26)**, 40/40 điểm bắt buộc. Có 2 cờ nhầm TODO-6 (`thieu_mat_na`) cần lưu ý khi review.
- [x] Sinh và rà `ket-qua/report_CAB-B01.csv`: **55 cờ** (29 hồ sơ, 14 DMS, 12 OMS). Không sửa nhãn nguồn vì QC yêu cầu ghi issue và hướng xử lý; không cần mở CVAT để hoàn thành phần này.
- [x] Cập nhật `ket-qua/issue_list.csv` với các issue I-042–I-046; ảnh 8 đang chờ tọa độ issue cụ thể.
- [x] Điền `report/team/group_report.md` bằng số liệu, cách kiểm, rủi ro và đề xuất **Hold**; còn chờ nhóm thống nhất.
- [x] Cập nhật báo cáo cá nhân Quang tại `report/team/2A202603056_NguyenVietQuang.md`.
- [ ] Khôi tự cập nhật báo cáo cá nhân hiện còn bản nháp; cần người viết xác nhận trải nghiệm và số liệu.
- [x] Sao chép mẫu sang `local/tu_cham_2A202603056.csv` và điền bằng chứng cho Day21–23.
- [ ] Tự chấm điểm 1–3 cho các buổi còn trống và xác nhận điểm Day21–23 trong Ô 5; tải file lên LMS bằng tài khoản cá nhân. URL fork cũng cần nộp trên LMS.
- [ ] Rà diff, commit và push các cập nhật lên fork sau khi chốt issue ảnh 8 và nhận thống nhất của nhóm về quyết định lô.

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
