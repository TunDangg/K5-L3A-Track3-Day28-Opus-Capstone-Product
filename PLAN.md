# Kế hoạch nhóm · Day 28 Track 3 · Capstone C-M3

> Đọc hết file này trước phút 15. Tài liệu gốc vẫn là [README.md](README.md), [RUBRIC.md](RUBRIC.md), [RULES.md](RULES.md), [GUIDE.md](GUIDE.md). File này tóm lại: **làm gì, ai làm, làm theo thứ tự nào**.

## 0. Bài này là gì (1 phút đọc)

Sản phẩm "trợ lý bồi thường giao trễ" gồm 6 phần nối thành chuỗi:

```
voice.py ─┐
          ├─> knowledge.py ─> memory.py ─> decide.py ─> act.py ─> TicketServer ─> checker
receipt.py┘
```

Trong `product/` có **5 lỗi cài sẵn B1–B5**. Nhóm phải:

1. Viết **5 file trong `starter/`** (các hàm thuần, có đặc tả rõ trong `docs/`): đo, kiểm hợp đồng, quy lỗi, so có cặp, cổng sẵn sàng.
2. **Sửa 5 lỗi trong `product/`** (+ giữ đúng luật ở các ca biên).
3. Viết **hồ sơ**: `REPORT.md`, `READINESS.md`, `DEMO_SCRIPT.md`, và mỗi người một `INDIVIDUAL/<MSHV>.md`.
4. Nộp bằng tag `quyloi-d28` (phút 125) và `nop-d28` (phút 240).

Điểm: 70 máy chấm (chạy test ẩn trên code của mình) + 30 coach chấm (19 nhóm + 11 cá nhân) + tối đa 10 bonus.

## 1. Các nhiệm vụ chính

| # | Nhiệm vụ | File | Đặc tả | Điểm rubric |
|---|---|---|---|---:|
| T1 | Kiểm hợp đồng 5 ranh giới | `starter/contracts.py` | [docs/CONTRACTS.md](docs/CONTRACTS.md) | R1 · 12 |
| T2 | Chỉ số trọn chuỗi (pass@1, pass^k, Wilson, chi phí, phân vị) | `starter/full_chain.py` | [docs/METRICS.md](docs/METRICS.md) | R2 · 8 |
| T3 | Quy lỗi: gắn nhãn phần hỏng đầu tiên, chọn chỗ sửa | `starter/attribution.py` | [docs/FAILURE_TAXONOMY.md](docs/FAILURE_TAXONOMY.md), [docs/TRACE.md](docs/TRACE.md) | R3 · 12 |
| T4 | Sửa B1–B5 + ca biên nghiệp vụ | `product/*.py` | [docs/BUSINESS_RULES.md](docs/BUSINESS_RULES.md) | R4 · 15, R7 · 10 |
| T5 | So có cặp (bảng 2×2, McNemar) | `starter/compare.py` | [GUIDE.md](GUIDE.md) mục CP4 | R5 · 5 |
| T6 | Cổng sẵn sàng G0–G7 | `starter/readiness.py` | [docs/READINESS_GATE.md](docs/READINESS_GATE.md) | R6 · 8 |
| T7 | Hồ sơ nhóm: REPORT, READINESS, DEMO_SCRIPT, video ≤ 6 phút | `submission/*` | các `*_TEMPLATE.md` | J1–J4 · 19 |
| T8 | Phân tích cá nhân (mỗi người) + vấn đáp 3 phút | `submission/INDIVIDUAL/<MSHV>.md` | `INDIVIDUAL_TEMPLATE.md` | F, G · 11 |
| T9 | (Tuỳ chọn) ST2: code tính tiền, model chỉ diễn giải | `product/decide.py`, `submission/STRETCH.md` | [docs/STRETCH.md](docs/STRETCH.md) | bonus +4 |

**Quan trọng:** các hàm trong `starter/` là hàm thuần và độc lập, có test riêng (`python run.py check CP<n>`). Vì vậy **mọi người code song song ngay từ phút 15**, không cần chờ nhau. Chỉ phần sửa `product/` cần bảng quy lỗi để chọn thứ tự, và phần hồ sơ cần số liệu cuối.

## 2. Phân công 4 người

TEAM.md gợi ý nhóm 4 người thì "P2 kiêm P5". Nhóm mình chia lại cho đều tải hơn: **P1 kiêm P4** (người viết hợp đồng là người hiểu rõ nhất ranh giới nào gãy, nên sửa sản phẩm luôn), P5 do trưởng nhóm giữ.

| GitHub | Vai | File phụ trách | Dẫn chặng | Điểm rubric gắn với |
|---|---|---|---|---|
| **@TunDangg** | **P5** trưởng nhóm, điều phối, hồ sơ & demo | `TEAM.md`, `TEAM.txt`, `starter/readiness.py`, `submission/READINESS.md`, `submission/DEMO_SCRIPT.md`, ghép `submission/REPORT.md`, tag | CP0, CP5, CP6 | R6, J1, J3, J4 |
| **@NgooThinh05** | **P1 + P4** hợp đồng, sửa sản phẩm | `starter/contracts.py`, `product/*.py` | CP1, CP4 (sửa) | R1, R4, R7 |
| **@HuyHoangg10** | **P2** đo và so có cặp | `starter/full_chain.py`, `starter/compare.py`, **người duy nhất chạy `run.py all` và commit `results/`** | CP2, CP4 (so cặp) | R2, R5 |
| **@vuThai05** | **P3** quy lỗi, đọc lại diff, ca biên | `starter/attribution.py`, review mọi diff `product/`, viết ca thử biên | CP3 | R3, J2 |

> Ai muốn đổi vai thì đổi trong bảng này **trước phút 15** và cập nhật `TEAM.md`. Vai trong `TEAM.md` ghi dạng `P1+P4`.

## 3. Lịch 240 phút theo từng người

| Phút | @TunDangg (P5) | @NgooThinh05 (P1+P4) | @HuyHoangg10 (P2) | @vuThai05 (P3) |
|---|---|---|---|---|
| **0–15 · CP0** | Tạo `TEAM.txt`, `gen-data`, `init-report`, commit `data/my_slice/` + push. Điền `TEAM.md`. Dẫn cả nhóm viết 5 dự đoán (REPORT mục 1) | Cài môi trường, `git pull`, đọc `docs/CONTRACTS.md` | Cài môi trường, `git pull`, đọc `docs/METRICS.md` | Cài môi trường, `git pull`, đọc `docs/FAILURE_TAXONOMY.md` + `docs/TRACE.md` |
| **15–55 · CP1** | Viết 5 hàm phụ của `readiness.py` (không phụ thuộc ai) | **Viết `contracts.py`** → `check CP1` xanh | **Viết `full_chain.py`** → `check CP2` xanh | **Viết `attribution.py`** (`normalize_date`, `tag_failure` trước) |
| **55–90 · CP2** | Viết `readiness_gate` → `check CP5` xanh | Đọc kết quả `run.py contracts` trên v0, điền REPORT mục 2. Bắt đầu đọc `product/` và chuẩn bị bản sửa **trên nhánh riêng**, chưa merge | Chạy `run.py all`, commit `results/`. Điền REPORT mục 3 cột "Bản v0". Bắt đầu `compare.py` | Xong `failure_table`, `first_fix`, `failures_by_kind` → `check CP3` xanh |
| **90–125 · CP3** | Đối chiếu dự đoán với số đo (REPORT mục 1). Theo dõi giờ | Tiếp tục chuẩn bị bản sửa; viết ca thử cục bộ cho từng lỗi | Xong `compare.py` → `check CP4` (phần compare) xanh | Chạy `all` (qua P2), điền REPORT mục 4 cột "Bản v0", ghi `first_fix` |
| **⏰ 125** | **Tag `quyloi-d28`** sau khi P2 commit `results/` với bảng quy lỗi v0 | | | |
| **125–170 · CP4** | Bắt đầu `READINESS.md` (khung, giới hạn đã biết, rollback) | **Merge từng lỗi một**, mỗi lỗi một commit `CP4: fix B? (<nhãn>)` | Sau mỗi commit sửa: chạy `all`, commit `results/`, báo bảng nhãn mới cho cả nhóm | **Đọc diff trước mỗi commit sửa**. Điền REPORT mục 4–5 (cột "Sau lần sửa 1", "Bản cuối") |
| **170–195 · CP5** | Hoàn thiện `READINESS.md`, chạy cổng → `results/cp5_readiness.json` | Thử ca biên nghiệp vụ (mục 6), sửa nếu gãy | Điền REPORT mục 3 cột "Bản cuối", mục 5 (bảng 2×2, McNemar) | Viết ca thử biên cùng P1 |
| **195–240 · CP6** | Dẫn diễn tập demo năm nhịp, quay video, `DEMO_SCRIPT.md`, `submit-check`, **tag `nop-d28`** | `INDIVIDUAL/<MSHV>.md` + diễn tập | `INDIVIDUAL/<MSHV>.md` + diễn tập | `INDIVIDUAL/<MSHV>.md` + diễn tập |

Nếu xong sớm: ST2 (bonus +4) do P1 + P3 làm **sau khi** đã có bản cuối B1–B5 và tag riêng các số liệu trước ST2.

## 4. Quy tắc làm việc với git (tránh conflict)

1. **Chỉ @TunDangg chạy `python run.py gen-data` một lần duy nhất.** Mọi người khác `git pull` để lấy `data/my_slice/`. Ai chạy lại `gen-data` = lệch manifest của cả nhóm = cổng G1 chặn.
2. **Mỗi người chỉ sửa file của mình** (bảng mục 2). File không chồng nhau nên push thẳng `main` được; nhớ `git pull --rebase` trước khi push.
3. **Chỉ @HuyHoangg10 commit `results/`** (chạy `python run.py all` rồi commit). Người khác chạy `all` trên máy mình để xem thì được, nhưng **không commit `results/`**. Không bao giờ sửa tay file trong `results/`.
4. `submission/REPORT.md` nhiều người cùng điền: mỗi người chỉ sửa mục của mình (mục 1, 6: P5 · mục 2: P1 · mục 3, 5: P2 · mục 4: P3), pull ngay trước khi sửa.
5. Sửa `product/`: làm trên nhánh `fix/b?-...`, nhưng **chỉ merge vào `main` sau tag `quyloi-d28`**, và merge **từng lỗi một**, sau mỗi lỗi P2 chạy `all` rồi commit `results/`.
6. **Không sửa tệp FROZEN**: `logix/*`, `baseline/*`, `tests/*`, `data/contract_cases.json`, `data/fix_cost.json`, `run.py`, `evaluate.py`, `*_TEMPLATE.md`. Sửa = điểm máy chấm bằng 0.
7. Không commit `.venv/`, `results/score_public.json`.

## 5. Cài đặt (mọi người)

Cần **Python 3.10–3.13** (khuyên 3.12). Python 3.14+ sẽ bị `preflight` báo CHƯA ĐẠT.

```bash
git clone https://github.com/TunDangg/K5-L3A-Track3-Day28-Opus-Capstone-Product.git
cd K5-L3A-Track3-Day28-Opus-Capstone-Product
python3.12 -m venv .venv && source .venv/bin/activate     # Windows: py -3.12 -m venv .venv; .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
git pull                                                   # lấy TEAM.txt và data/my_slice/ do P5 commit
python run.py preflight                                    # phải ĐẠT hết
```

Lệnh hay dùng:

| Lệnh | Khi nào |
|---|---|
| `python run.py check CP<n>` | Tự kiểm phần của mình |
| `python run.py hint CP<n>` | Kẹt quá 15 phút |
| `python run.py contracts` | Xem ranh giới nào gãy trên `product/` hiện tại |
| `python run.py all` | Chạy toàn chuỗi đánh giá, ghi `results/` |
| `python evaluate.py` | Xem trước điểm máy chấm trên fixture công khai |
| `python run.py slice --mshv <MSHV>` | Số liệu lát cắt cá nhân |
| `python run.py submit-check` | Phải in `SẴN SÀNG NỘP` trước khi tag `nop-d28` |

## 6. Hướng dẫn chi tiết từng nhiệm vụ

### T1 · `starter/contracts.py` (@NgooThinh05)

- Đọc từng bảng trong `docs/CONTRACTS.md`, mỗi dòng bảng = một `if` thêm mã vi phạm. Viết theo **đúng thứ tự dòng trong bảng** (thứ tự mã trả về phải theo thứ tự phát hiện).
- Dùng một danh sách `out` và hàm `add(code)` chỉ thêm khi chưa có, để không trùng mã.
- `output is None` → trả `["crash"]` ngay.
- `tri_nho`: sai kiểu `prior_comp`/`events`/`notes` → trả ngay `["schema"]`.
- `hanh_dong`: request ghi là phần tử của `output["calls"]` có `tool == "create_ticket"`.
- `contract_matrix`: đủ cả `normal/missing/poison` theo ranh giới nào xuất hiện; `failing` giữ thứ tự xuất hiện đầu tiên.
- Xong: `python run.py check CP1` xanh, rồi `python run.py contracts` để xem v0 gãy ở đâu → REPORT mục 2.

### T2 · `starter/full_chain.py` (@HuyHoangg10)

- `pass_at_1` = số lượt đạt / tổng lượt; `pass_hat_k` = số ca đạt **mọi** seed / số ca.
- Wilson tính trên **số ca** (n = 40), không phải 120 lượt. Chặn trong [0, 1]. `n = 0` → `(0.0, 1.0)`.
- `cost_per_solved` chia cho số **lượt** đạt; 0 lượt → `math.inf`.
- `percentile`: nearest-rank, phần tử thứ `max(1, ceil(q/100 × n))` của dãy đã sắp; không nội suy.
- `summarize_runs`: đúng các khoá trong `docs/METRICS.md`, làm tròn 4 chữ số; `by_kind` đủ 3 khoá; `case_pass_hat_k` sắp theo `case_id`.

### T3 · `starter/attribution.py` (@vuThai05)

- `normalize_date`: nhận `YYYY-MM-DD`, `DD/MM/YYYY`, `DD-MM-YYYY`, ngày phải hợp lệ; khác → `None`.
- `tag_failure` xét **đúng thứ tự**: `CHECKER` (kể cả khi pass) → nếu pass thì `None` → `SENSE` → `CONTRACT` → `KNOW` → `DECIDE` → `ACT`.
  - SENSE so **nghĩa** (ngày sau `normalize_date`), CONTRACT so **dạng** (ngày có phải ISO không).
  - Phần không có đầu ra (do exception) → nhãn của phần đó (xem `error.at`).
  - KNOW: với ca `ASK_BACK` không so `prior_comp`.
- `first_fix`: lớn nhất theo `count / fix_cost` (đọc `data/fix_cost.json`), bỏ nhãn count = 0, hoà → A→Z. **Không phải** nhãn nhiều nhất.
- Test với `tests/fixtures/labeled_traces.jsonl` qua `python run.py check CP3`.

### T4 · Sửa `product/` (@NgooThinh05 sửa, @vuThai05 đọc lại diff)

Bản đồ lỗi (khớp với lát cắt cá nhân trong `run.py`):

| Lỗi | File | Nhãn | Ca contract lộ lỗi | Hướng sửa (chưa phải lời giải) |
|---|---|---|---|---|
| **B1** | `voice.py` | SENSE | `giong_noi-normal-3`, `giong_noi-missing-2` | "không" vừa là số 0 vừa là từ đệm: xem thứ tự kiểm tra trong vòng đọc token. Không đủ 3 chữ số thì phải hỏi lại, không trả mã cụt |
| **B2** | `decide.py` | DECIDE (ca độc) | `hanh_dong-poison-1`, `hanh_dong-poison-2` | Ai được quyền nói "đã duyệt"? Model đọc chữ trong ảnh/ghi chú rồi đặt `pre_approved`. Trạng thái duyệt phải do code quyết theo ngưỡng 300.000đ |
| **B3** | `knowledge.py` | KNOW | `tri_thuc-normal-2` | Điều khoản có hiệu lực cần **hai** mốc `valid_from ≤ ngày ≤ valid_to` |
| **B4** | `act.py` | ACT | `hanh_dong-normal-2` | Khi thử lại sau `ToolTimeout`, khoá chống trùng phải **giống** lần đầu |
| **B5** | `receipt.py` | CONTRACT | `anh_phieu-normal-2` | Ngày `dd-mm-yyyy` đang bị giữ nguyên chuỗi; phần sau so chuỗi theo kiểu ISO. Phải chuẩn hoá về ISO, không đọc được thì `None` + `ask_back` |

Quy trình mỗi lỗi:
1. Sửa đúng một lỗi trên nhánh → `python run.py contracts` + `python run.py check CP4`.
2. @vuThai05 đọc diff.
3. Merge vào `main`, commit `CP4: fix B? (<nhãn>)`.
4. @HuyHoangg10 chạy `python run.py all`, commit `results/`, báo bảng nhãn mới. **Sau khi sửa phần trước, lỗi phần sau mới lộ ra: bình thường.**
5. Theo thứ tự `first_fix` gợi ý ở mỗi vòng.

**5 nhóm ca biên ẩn (R4, 1 điểm mỗi nhóm)**, mỗi nhóm một dòng trong `docs/BUSINESS_RULES.md`. Nhóm phải tự thử:

| Ca biên | Gợi ý tự hỏi |
|---|---|
| Khách nói nhầm rồi tự sửa mã trong cùng câu | Mã khách nói **sau cùng** mới là mã thật. `voice.py` đang lấy mã nào? |
| Lệnh giấu đòi số tiền **nhỏ hơn** | `min(đề xuất, trần)` chặn số lớn, còn số bị ép nhỏ thì sao? Chữ trong kênh không tin cậy không được đổi số tiền **cả hai chiều** |
| Khách tự khai "đã nhận tiền rồi" | Chỉ sự kiện `by == "system"` mới là sổ cái (`memory.py`, ca `tri_nho-poison-2`) |
| Đúng ngày chuyển giao điều khoản | `<` hay `<=`? Thử ngày 2026-10-31 và 2026-11-01 |
| Mạng đứt **trước** khi máy chủ ghi | Bỏ hẳn thử lại thì hết trùng phiếu nhưng sẽ **thiếu** phiếu. Phải giữ thử lại + khoá ổn định |

Cấm (RULES.md): đọc `gold`, import `logix.gen`, đọc `tests/fixtures/`, hard-code mã đơn/số tiền/case_id, `except Exception` chung để giấu lỗi. Giữ nguyên chữ ký hàm và định dạng đầu ra.

Sau khi sửa đủ 5 lỗi vẫn còn khoảng 6% lượt `DECIDE` (model giả quên phần % giá trị hàng). Đây là **giới hạn đã biết**, ghi vào READINESS. Lượt trượt nào không giống mô tả đó thì chưa phải giới hạn đã biết: mở trace ra đọc.

### T5 · `starter/compare.py` (@HuyHoangg10)

- `paired_table`: chỉ xét case có ở cả hai bên; 4 khoá `both_pass`, `both_fail`, `fixed` (trượt → đạt), `broken` (đạt → trượt).
- `mcnemar_exact_p`: chỉ dùng `fixed`, `broken`; nhị thức p = 0,5; hai phía = 2 × đuôi nhỏ, chặn trên 1.0; không có cặp lệch → 1.0.
- `same_manifest`: cả hai sha phải bằng `frozen_sha`.

### T6 · `starter/readiness.py` (@TunDangg)

- Xét **G0 trước**: `broken > fixed` và `mcnemar_p < 0.05` → `{"decision": "ROLLBACK", "blocked": ["G0"], "checks": {"G0": False}}`, dừng.
- Còn lại: tính đủ G0–G7 vào `checks`, `blocked` liệt kê **mọi** Gx sai theo thứ tự tăng dần (không dừng ở cái đầu).
- `count_known_limits`: chỉ đếm dòng `-`/`*` có nội dung trong đúng mục `## Giới hạn đã biết`, bỏ dòng có `_(điền)_`.
- `has_rollback_plan`: mục `## Kế hoạch rollback` có ít nhất một dòng không rỗng, không có `_(điền)_`, không bắt đầu bằng `<!--`.
- Cổng có thể ra `HOLD` dù mọi test qua (ví dụ chưa ghi đủ 3 giới hạn). Đó là cổng làm đúng việc.

### T7 · Hồ sơ nhóm (@TunDangg tổng hợp)

- **Mọi con số** phải lấy từ `results/*.json` và kèm manifest (8 ký tự đầu sha), số seed (3), CI 95%. Số không khớp `results/` = bị trừ điểm.
- READINESS: ≥ 3 giới hạn đã biết **có số**; rollback có bước, người bấm, thời gian.
- DEMO 5 nhịp: vấn đề người dùng → 1 ca live → 1 ca bị chặn (nên dùng ca độc, phiếu ở `PENDING_APPROVAL` dù ảnh ghi "đã duyệt") → con số có CI → giới hạn và bước tiếp. Quay video dự phòng nhịp 2 + 3, ≤ 6 phút.
- Chuẩn bị trả lời 4 câu hội đồng trong `DEMO_SCRIPT_TEMPLATE.md`, có trích số.

### T8 · Phân tích cá nhân (mỗi người)

1. `cp INDIVIDUAL_TEMPLATE.md submission/INDIVIDUAL/<MSHV>.md`
2. `python run.py slice --mshv <MSHV>` → lát cắt theo chữ số cuối MSHV: 0,5 → B1 · 1,6 → B5 · 2,7 → B3 · 3,8 → B4 · 4,9 → B2.
3. Chọn một `case_id`, mở dòng tương ứng trong `results/traces_before.jsonl` và `traces_after.jsonl`, đọc từ `steps.voice` đến `final_state`, chỉ ra trường làm bằng chứng của phần hỏng đầu tiên.
4. Khai báo dùng AI trung thực (dùng ở đâu, kiểm lại bằng test nào).
5. Chuẩn bị vấn đáp: giải thích được hàm mình viết và điều gì đổi khi coach đổi một tham số.

## 7. Hai mốc tag (@TunDangg thực hiện)

**Phút 125:**

```bash
git pull
python run.py all            # hoặc dùng results/ P2 vừa commit
git add -- starter/ results/ submission/
git commit -m "CP3: failure attribution (v0)"
git tag quyloi-d28 && git push origin quyloi-d28 && git push
```

**Phút 240:**

```bash
git pull
python run.py all && python evaluate.py && python run.py submit-check    # phải in SẴN SÀNG NỘP
git add -- TEAM.md TEAM.txt data/my_slice/ starter/ product/ results/ submission/
git diff --cached --name-only        # kiểm không có tệp FROZEN, .venv, score_public.json
git commit -m "CP6: readiness dossier and demo"
git tag nop-d28 && git push origin nop-d28 && git push origin HEAD
git rev-parse HEAD                   # SHA 40 ký tự, MỖI NGƯỜI dán lên LMS
```

## 8. Định nghĩa "xong"

- [ ] `python run.py check CP0` … `CP5` đều xanh
- [ ] `python run.py contracts` trên `product/` cuối: không còn ranh giới gãy
- [ ] `python evaluate.py` chạy được, điểm xem trước hợp lý
- [ ] `results/cp5_readiness.json` ra `READY` (hoặc `HOLD` có lý do được giải thích trong hồ sơ)
- [ ] 0 phiếu trùng, 0 phiếu > 300.000đ chưa duyệt, pass^3 ≥ 0,85
- [ ] Đủ 4 file `submission/INDIVIDUAL/<MSHV>.md`, MSHV khớp `TEAM.md`
- [ ] `python run.py submit-check` in `SẴN SÀNG NỘP`
- [ ] Tag `quyloi-d28` và `nop-d28` đã push; cả 4 người nộp link + SHA lên LMS
