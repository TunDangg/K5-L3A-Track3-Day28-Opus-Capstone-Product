# Thành viên và phân công · Day 28 Track 3

- Tên nhóm: Opus (lớp L3A)
- Mã nhóm (ghi giống hệt trong `TEAM.txt`): L3A-OPUS

| Họ và tên | MSHV | Vai | Phần việc |
| --- | --- | --- | --- |
| Trần Tuấn Đăng | 2202603618 | P5 | Trưởng nhóm, điều phối; CP0, CP5, CP6; `starter/readiness.py`, `READINESS.md`, `DEMO_SCRIPT.md`, tag |
| Ngô Đức Thịnh | 2202603548 | P1+P4 | `starter/contracts.py`, `product/*.py`, REPORT mục 2 & bảng lỗi mục 5 (MSHV gốc: 2A202603548) |
| Ngô Huy Hoàng | 2202603622 | P2 | `starter/full_chain.py` (CP2), `starter/compare.py` (CP4); chạy `run.py all`, commit `results/` |
| Vũ Quang Thái | 2202603545 | P3 | `starter/attribution.py` (CP3); đọc lại diff `product/`, ca thử biên |

MSHV ghi dạng chỉ chữ số theo yêu cầu của `run.py` (bỏ chữ `A`: `2A202603618` → `2202603618`). Tệp cá nhân: `submission/INDIVIDUAL/<MSHV chỉ số>.md`.

| Mã | Vai | Dẫn chặng | Việc chính |
| --- | --- | --- | --- |
| P1 | Trưởng hợp đồng | CP1 (15–55′) | `starter/contracts.py`; mỗi ranh giới có ca đúng, thiếu, độc |
| P2 | Trưởng đo | CP2, CP4 so cặp | `starter/full_chain.py`, `starter/compare.py`; mọi số có k, n, CI |
| P3 | Trưởng quy lỗi | CP3 (90–125′) | `starter/attribution.py`; bảng nhãn trước/sau, lý do chọn chỗ sửa |
| P4 | Trưởng sửa sản phẩm | CP4 (125–170′) | `product/*.py`; mỗi lỗi một commit, chạy lại `all` sau mỗi lỗi |
| P5 | Trưởng hồ sơ và demo, điều phối | CP0, CP5, CP6 | `starter/readiness.py`, `READINESS.md`, `DEMO_SCRIPT.md`; giữ giờ và tag |

Nhóm 4 người: P2 kiêm P5. Nhóm 3 người: P1 kiêm P3, P2 kiêm P5. Ở CP4, cả nhóm cùng đọc bảng quy lỗi; P4 sửa, một người khác đọc lại diff trước khi commit.

Điền tệp này trước phút 15. Cột MSHV chỉ ghi chữ số: `submit-check` dùng nó để tìm `submission/INDIVIDUAL/<MSHV>.md` của từng người, và chữ số cuối chọn lát cắt phân tích cá nhân.
