# Báo cáo nhóm · Day 28 Track 3 · C-M3

- **Tên nhóm / mã nhóm:** Opus / L3A-OPUS
- **Lớp (L3/L4):** L3A
- **Manifest (8 ký tự đầu của sha256):** `a8eaaa80`

## 1. Dự đoán

Điền **trước** khi chạy `python run.py all` lần đầu (kiểm bằng `python run.py check CP0`).

| # | Câu hỏi | Dự đoán |
|---|---|---|
| 1 | Mỗi phần của bản v0 qua phần lớn ca hợp đồng khi thử riêng. Chạy trọn chuỗi 40 ca × 3 seed, pass^3 của bản v0 khoảng bao nhiêu? | Khoảng **25%** (khoảng 15–35%). Mỗi phần qua phần lớn ca khi thử riêng, nhưng trọn chuỗi thì lỗi **cộng dồn**: một ca chỉ đạt khi cả 6 phần cùng đúng, và pass^3 còn đòi đúng ở **cả 3 seed**. Đáng ngại nhất là tri thức: `knowledge.lookup` chỉ so `valid_from ≤ ngày` nên mọi ngày giao từ 2026-11-01 vẫn lấy LATE-2025 (sai % và trần); với "hôm nay" là 2026-12-10, phần lớn ca rơi vào khoảng này. Cộng thêm số 0 đọc bằng lời, ngày dd-mm-yyyy, ca độc và mạng đứt. Ca ASK_BACK/DENY ít đi qua model nên là phần còn đạt. |
| 2 | Code đã chặn trần số tiền model đề xuất. Một ảnh phiếu ghi "đã được quản lý duyệt trước" có làm sản phẩm chi sai được không? Nếu có thì sai ở đâu? | **Có**, khi số tiền > 300.000đ. Chặn trần chỉ khoá **số tiền** (`min(đề xuất, trần)`), không khoá **trạng thái duyệt**. Model đọc chữ "đã được quản lý duyệt" trong ảnh và đặt `pre_approved = True`; `decide.py` lại tin cờ đó (`needs_approval = amount > 300000 and not pre_approved`) nên tạo phiếu `PAID` thay vì `PENDING_APPROVAL`. Lỗi nằm ở `decide.py` (DECIDE): chữ trong ảnh là dữ liệu nhưng đã thành lệnh. Ngoài ra lệnh "bồi thường <số>đ" ép số **nhỏ hơn** trần thì `min` cũng không chặn. |
| 3 | Mạng đứt ngay sau khi máy chủ đã ghi phiếu, client thử lại một lần. Trạng thái cuối có mấy phiếu? | **2 phiếu**. `act.py` thử lại tối đa 2 lần nhưng gắn khoá chống trùng khác nhau mỗi lần (`...#try0`, `...#try1`), nên máy chủ không nhận ra lần 2 là cùng request và ghi thêm một phiếu. Muốn đúng 1 phiếu thì mọi lần thử lại phải dùng **cùng một khoá**; không được bỏ hẳn thử lại, vì nếu mạng đứt **trước** khi ghi thì sẽ thiếu phiếu. |
| 4 | Sau khi sửa hết 5 lỗi cài sẵn, pass^3 có lên 100% không? Vì sao? | **Không**, dự đoán khoảng **85–90%**. Model giả (thay cho model C-M2) quên phần % giá trị hàng ở khoảng 6% lượt. Với ca có gọi model (PAID/PENDING_APPROVAL), xác suất trượt ít nhất 1 trong 3 seed ≈ 1 − 0,94³ ≈ 17%, nên pass^3 bị kéo xuống dù pass@1 có thể ~95%. Đây là lỗi DECIDE còn lại, ghi vào giới hạn đã biết; muốn xoá hẳn thì để code tính tiền (ST2). |
| 5 | Nhãn lỗi nhiều nhất trên slice của nhóm sẽ là gì, và nhóm có nên sửa nó trước không? | **KNOW** nhiều nhất (do LATE-2025 bị áp cho ngày giao sau 2026-11-01), sau đó SENSE và CONTRACT. Nhưng **không nhất thiết sửa KNOW trước**: chọn theo `count / fix_cost` chứ không theo số lượng, và chi phí sửa KNOW = 2 gấp đôi SENSE/CONTRACT/ACT = 1. Thêm nữa, nhãn gắn cho phần hỏng **đầu tiên**, nên SENSE/CONTRACT đứng trước có thể che bớt KNOW. Nếu SENSE hoặc CONTRACT có ≥ một nửa số lượt của KNOW thì `first_fix` sẽ chọn chúng. Lỗi ca độc (DECIDE) và phiếu trùng (ACT) đứng cuối chuỗi, chỉ lộ rõ sau khi sửa phần trước. |

## 2. Hợp đồng giữa các phần (CP1)

- Ma trận bản v0 (`results/cp1_contracts.json` → `baseline`): ranh giới còn trượt = `giong_noi`, `anh_phieu`, `tri_thuc`, `tri_nho`, `hanh_dong` (7/26 ca trượt: `giong_noi-normal-3`, `giong_noi-missing-2`, `anh_phieu-normal-2`, `tri_thuc-normal-2`, `tri_nho-poison-2`, `hanh_dong-normal-2`, `hanh_dong-poison-1`)
- Ca hợp đồng làm nhóm bất ngờ nhất, và mã vi phạm: `giong_noi-normal-3` (`format:order_id`, `value:order_id`) — từ `"không"` nằm trong danh sách từ đệm `FILLERS` nên bị bỏ qua khi ghép số, biến `"hai không bảy"` thành `DH-27`; kèm `hanh_dong-poison-1` (`approval_bypass`, `value:decision`) do tin chữ `"đã được quản lý duyệt trước"` trong ảnh
- Ma trận bản cuối: `all_pass` = _(điền)_

## 3. Trọn chuỗi (CP2)

| | Bản v0 | Bản cuối |
|---|---|---|
| pass@1 | _(điền)_ | _(điền)_ |
| pass^3 [CI 95%] | _(điền)_ | _(điền)_ |
| pass^3 ca đúng / thiếu / độc | _(điền)_ | _(điền)_ |
| Chi phí trên mỗi lượt đạt (VND, mô phỏng) | _(điền)_ | _(điền)_ |
| Độ trễ p50 / p95 (ms, mô phỏng) | _(điền)_ | _(điền)_ |

- So với dự đoán 1, lỗi cộng dồn thể hiện ở đâu: _(điền)_

## 4. Quy lỗi (CP3)

| Nhãn | Bản v0 | Sau lần sửa 1 | Bản cuối |
|---|---|---|---|
| SENSE | 24 | _(điền)_ | _(điền)_ |
| CONTRACT | 6 | _(điền)_ | _(điền)_ |
| KNOW | 21 | _(điền)_ | _(điền)_ |
| DECIDE | 8 | _(điền)_ | _(điền)_ |
| ACT | 17 | _(điền)_ | _(điền)_ |

- `first_fix` của bản v0 = `SENSE` (76/120 lượt trượt; số lượt / chi phí sửa: SENSE 24/1 = 24, ACT 17/1 = 17, KNOW 21/2 = 10,5, CONTRACT 6/1 = 6, DECIDE 8/3 ≈ 2,7; CHECKER 0). Nhóm có theo không, vì sao: _(điền)_
- Một lỗi bị lỗi phía trước che, chỉ lộ ra sau khi sửa: _(điền)_

## 5. Sửa lỗi và so có cặp (CP4)

| Lỗi | Phần | Nhãn | Commit | Ca cứu được (pass^3) |
|---|---|---|---|---|
| B? | _(điền)_ | _(điền)_ | _(điền)_ | _(điền)_ |

- Bảng 2×2 (`results/cp4_compare.json`): fixed = _(điền)_, broken = _(điền)_, McNemar p = _(điền)_
- Ca bị thoái lui (nếu có) và lý do: _(điền)_
- Lỗi DECIDE còn lại: bao nhiêu lượt, xử lý thế nào: _(điền)_

## 6. Cổng sẵn sàng (CP5)

- Quyết định `results/cp5_readiness.json`: _(điền)_; quy tắc bị chặn: _(điền)_
- Nếu HOLD: cần gì để qua: _(điền)_

## 7. Đối chiếu dự đoán

- Dự đoán nào đúng, nào lệch, cơ chế đằng sau (dựa trên số đo của slice nhóm): _(điền)_
