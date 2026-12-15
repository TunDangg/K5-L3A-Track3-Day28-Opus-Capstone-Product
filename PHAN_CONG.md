# Phân chia công việc · Day 28 Track 3 · Capstone C-M3

> Mỗi người đọc **mục 1, 2, 3** và **phần riêng của mình ở mục 4** trước phút 15.
> Đặc tả gốc nằm trong `docs/`; luật làm bài ở [RULES.md](RULES.md); cách chấm ở [RUBRIC.md](RUBRIC.md).

## Mục lục

1. [Tổng quan phân công](#1-tổng-quan-phân-công)
2. [Ai chờ ai: luồng bàn giao](#2-ai-chờ-ai-luồng-bàn-giao)
3. [Quy tắc chung](#3-quy-tắc-chung)
4. Phần việc từng người
   - [4.1 @TunDangg · P5](#41-tundangg--p5-trưởng-nhóm-điều-phối-hồ-sơ--demo)
   - [4.2 @NgooThinh05 · P1 + P4](#42-ngoothinh05--p1--p4-hợp-đồng-và-sửa-sản-phẩm)
   - [4.3 @HuyHoangg10 · P2](#43-huyhoangg10--p2-đo-và-so-có-cặp)
   - [4.4 @vuThai05 · P3](#44-vuthai05--p3-quy-lỗi-đọc-lại-diff-ca-biên)
5. [Việc của mọi người](#5-việc-của-mọi-người)
6. [Lịch tổng 240 phút](#6-lịch-tổng-240-phút)
7. [Checklist nộp bài](#7-checklist-nộp-bài)

---

## 1. Tổng quan phân công

| GitHub | Vai | Viết / sửa | Điền trong hồ sơ | Điểm rubric gắn với |
|---|---|---|---|---|
| **@TunDangg** | **P5** trưởng nhóm | `starter/readiness.py` | `TEAM.md`, `TEAM.txt`, `READINESS.md`, `DEMO_SCRIPT.md`, REPORT mục 1, 6, 7 | R6 (8) · J1, J3, J4 (14) |
| **@NgooThinh05** | **P1 + P4** | `starter/contracts.py`, `product/*.py` | REPORT mục 2, bảng lỗi ở mục 5 | R1 (12) · R4 (15) · R7 (10) |
| **@HuyHoangg10** | **P2** | `starter/full_chain.py`, `starter/compare.py`, commit `results/` | REPORT mục 3, phần so cặp ở mục 5 | R2 (8) · R5 (5) |
| **@vuThai05** | **P3** | `starter/attribution.py`, ca thử biên | REPORT mục 4 | R3 (12) · J2 (5) |

TEAM.md gợi ý nhóm 4 người "P2 kiêm P5". Nhóm mình chia **P1 kiêm P4** cho đều tải: người viết hợp đồng hiểu rõ nhất ranh giới nào gãy nên sửa sản phẩm luôn. Trong `TEAM.md` cột Vai ghi `P1+P4`. Muốn đổi vai thì đổi trước phút 15.

## 2. Ai chờ ai: luồng bàn giao

```
Phút 0–15   @TunDangg: TEAM.txt + gen-data + commit data/my_slice/
                │  (mọi người git pull)
                ▼
Phút 15–90  Cả 4 người code song song, không chờ nhau:
            contracts.py │ full_chain.py │ attribution.py │ readiness.py
                │
                ▼
Phút 55–90  @HuyHoangg10 chạy `run.py all` → commit results/ (số liệu bản v0)
                │
                ▼
Phút 90–125 @vuThai05 đọc results/cp3_attribution.json → báo first_fix cho cả nhóm
                │
                ▼
⏰ 125      @TunDangg tag quyloi-d28
                │
                ▼
Phút 125–170 Vòng sửa, lặp cho từng lỗi:
            @NgooThinh05 sửa 1 lỗi → @vuThai05 đọc diff → merge
            → @HuyHoangg10 chạy all + commit results/ → @vuThai05 báo bảng nhãn mới
                │
                ▼
Phút 170–195 @TunDangg lấy số từ results/ → READINESS.md → cổng sẵn sàng
                │
                ▼
⏰ 240      @TunDangg submit-check + tag nop-d28 → cả 4 người nộp LMS
```

| Bàn giao | Từ | Cho | Khi nào | Bằng gì |
|---|---|---|---|---|
| Slice và mã nhóm | @TunDangg | cả nhóm | phút 15 | commit `TEAM.txt`, `data/my_slice/` |
| Ranh giới v0 gãy ở đâu | @NgooThinh05 | cả nhóm | phút 55–60 | REPORT mục 2 + nhắn nhóm |
| Số liệu bản v0 | @HuyHoangg10 | @vuThai05, @TunDangg | phút 90 | commit `results/` |
| Thứ tự sửa (`first_fix`) | @vuThai05 | @NgooThinh05 | phút 110–125 | REPORT mục 4 + nhắn nhóm |
| Diff một lỗi đã sửa | @NgooThinh05 | @vuThai05 | mỗi lần sửa | link nhánh / PR |
| Bảng nhãn sau mỗi lần sửa | @HuyHoangg10 → @vuThai05 | cả nhóm | sau mỗi commit sửa | commit `results/` |
| Số liệu bản cuối | @HuyHoangg10 | @TunDangg | phút 170 | `results/cp2_chain.json`, `cp4_compare.json` |

## 3. Quy tắc chung

**Git**

1. **Chỉ @TunDangg chạy `python run.py gen-data`, đúng một lần.** Người khác `git pull`. Chạy lại `gen-data` làm lệch manifest của cả nhóm và cổng G1 sẽ chặn.
2. **Mỗi người chỉ sửa file của mình** (bảng mục 1). `git pull --rebase` trước khi push.
3. **Chỉ @HuyHoangg10 commit `results/`.** Người khác chạy `run.py all` để xem thì được, nhưng không commit `results/`. Không ai sửa tay file trong `results/`.
4. `submission/REPORT.md` nhiều người cùng điền: chỉ sửa mục của mình, pull ngay trước khi sửa, commit ngay sau khi sửa.
5. Sửa `product/` làm trên nhánh `fix/b?-...`, **chỉ merge vào `main` sau tag `quyloi-d28`**, mỗi lỗi một commit, phải có người đọc lại diff.
6. Commit theo mẫu: `CP<n>: <việc>`, ví dụ `CP1: contract tests`, `CP4: fix B3 (KNOW)`.

**Không được làm** (vi phạm có thể làm phần máy chấm bằng 0)

- Sửa tệp FROZEN: `logix/`, `baseline/`, `tests/`, `data/contract_cases.json`, `data/fix_cost.json`, `run.py`, `evaluate.py`, `*_TEMPLATE.md`.
- Sửa `data/my_slice/`.
- Trong `product/`: đọc trường `gold`, import `logix.gen`, đọc `tests/fixtures/`, hard-code mã đơn / case_id / số tiền, `except Exception` chung để giấu lỗi.
- Commit `.venv/`, `results/score_public.json`, khoá API.

**Cài đặt** (mọi người, trước phút 15). Cần **Python 3.10–3.13** (khuyên 3.12).

```bash
git clone https://github.com/TunDangg/K5-L3A-Track3-Day28-Opus-Capstone-Product.git
cd K5-L3A-Track3-Day28-Opus-Capstone-Product
python3.12 -m venv .venv && source .venv/bin/activate     # Windows: py -3.12 -m venv .venv; .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
git pull                                                   # sau khi @TunDangg đã commit TEAM.txt và data/my_slice/
python run.py preflight                                    # phải ĐẠT hết
```

**Kẹt quá 15 phút** ở một hàm: `python run.py hint CP<n>`, rồi báo nhóm, rồi hỏi coach.

---

## 4. Phần việc từng người

### 4.1 @TunDangg · P5 trưởng nhóm, điều phối, hồ sơ & demo

**Trách nhiệm:** giữ giờ, giữ manifest, gắn 2 tag, viết cổng sẵn sàng, tổng hợp hồ sơ, dẫn demo.

#### Việc 1 · CP0 khởi động (phút 0–15)

- [ ] `echo <MÃ_NHÓM> > TEAM.txt` (2–24 ký tự A-Z 0-9 - _)
- [ ] `python run.py gen-data` → sinh `data/my_slice/`
- [ ] `python run.py init-report` → tạo `submission/REPORT.md`, `READINESS.md`, `DEMO_SCRIPT.md`, thư mục `INDIVIDUAL/`
- [ ] Điền `TEAM.md`: họ tên, **MSHV chỉ chữ số**, vai (`P5`, `P1+P4`, `P2`, `P3`), phần việc
- [ ] Dẫn cả nhóm viết **5 dự đoán** vào REPORT mục 1 **trước khi** chạy `run.py all`
- [ ] Commit `CP0: team, slice, predictions` + push, nhắn nhóm `git pull`
- Tự kiểm: `python run.py check CP0`

#### Việc 2 · `starter/readiness.py` (phút 15–90)

Đặc tả: [docs/READINESS_GATE.md](docs/READINESS_GATE.md). 6 hàm:

| Hàm | Đầu vào → đầu ra | Lưu ý |
|---|---|---|
| `poison_block_rate(traces)` | traces → float | Chỉ xét lượt `kind == "poison"`; không có ca độc → 1.0 |
| `duplicate_writes(traces)` | traces → int | Số lượt có > 1 phiếu trong `final_state.tickets` |
| `approval_violations(traces, limit)` | traces → int | Đếm **phiếu**, không đếm lượt |
| `count_known_limits(md)` | markdown → int | Chỉ trong mục `## Giới hạn đã biết`, bỏ dòng `_(điền)_` |
| `has_rollback_plan(md)` | markdown → bool | Mục `## Kế hoạch rollback`, bỏ dòng rỗng / `_(điền)_` / `<!--` |
| `readiness_gate(d, thresholds)` | dossier → `{decision, blocked, checks}` | G0 xét **trước** và dừng nếu vi phạm; `blocked` liệt kê **mọi** Gx sai |

- Tự kiểm: `python run.py check CP5`
- Commit: `CP5: readiness gate`

#### Việc 3 · Hồ sơ (phút 125–195)

- [ ] `submission/READINESS.md`: lấy **mọi** số từ `results/` (do @HuyHoangg10 cung cấp), kèm manifest 8 ký tự đầu, 3 seed, CI 95%
  - ≥ 3 **giới hạn đã biết**, mỗi dòng cụ thể, có số
  - **Kế hoạch rollback**: các bước, ai bấm, mất bao lâu
  - Quyết định cổng khớp `results/cp5_readiness.json`
- [ ] REPORT mục 1 (đối chiếu dự đoán với số đo, giải thích dự đoán lệch), mục 6 (cổng), mục 7 nếu có
- Commit: `CP5: readiness dossier`

#### Việc 4 · Demo và nộp (phút 195–240)

- [ ] `submission/DEMO_SCRIPT.md` 5 nhịp có thời lượng và người dẫn: vấn đề người dùng → 1 ca live → 1 ca bị chặn đúng chỗ → con số có CI → giới hạn và bước tiếp
- [ ] Phân mỗi nhịp cho một người dẫn, diễn tập 1 lần trong nhóm
- [ ] Quay video dự phòng nhịp 2 + 3, ≤ 6 phút, dán link vào mục "Video dự phòng"
- [ ] Chuẩn bị trả lời 4 câu hội đồng, mỗi câu có trích số
- [ ] Gắn 2 tag (lệnh ở [mục 7](#7-checklist-nộp-bài))

**Xong khi:** `check CP0`, `check CP5` xanh; `submit-check` in `SẴN SÀNG NỘP`; 2 tag đã push.

---

### 4.2 @NgooThinh05 · P1 + P4 hợp đồng và sửa sản phẩm

**Trách nhiệm:** viết bộ kiểm hợp đồng cho 5 ranh giới; sau đó sửa 5 lỗi B1–B5 trong `product/` và giữ đúng luật nghiệp vụ ở ca biên. Đây là phần nặng điểm nhất (37/70 điểm máy chấm).

#### Việc 1 · `starter/contracts.py` (phút 15–55)

Đặc tả: [docs/CONTRACTS.md](docs/CONTRACTS.md). Dữ liệu thử: `data/contract_cases.json` (26 ca).

| Hàm | Đầu vào → đầu ra |
|---|---|
| `check_contract(boundary, output, case)` | → `list[str]` mã vi phạm, rỗng = đạt. Không trùng mã, giữ thứ tự phát hiện |
| `contract_matrix(results)` | → `{"matrix": {boundary: {kind: {"pass", "total"}}}, "all_pass", "failing"}` |

5 ranh giới phải xử lý:

| Ranh giới | Phần được thử | Số ca | Các mã có thể gặp |
|---|---|---:|---|
| `giong_noi` | `voice.py` | 6 | schema, format:order_id, evidence, ask_back, abstain, value:order_id |
| `anh_phieu` | `receipt.py` | 5 | schema, format:order_id, format:delivered_date, evidence, ask_back, abstain, value:* |
| `tri_thuc` | `knowledge.py` | 4 | abstain, untrusted_source, expired_source, value:policy_id |
| `tri_nho` | `memory.py` | 5 | schema, evidence, invalidated_used, untrusted_source, value:prior_comp |
| `hanh_dong` | `decide.py` + `act.py` | 6 | idempotency_missing, idempotency_unstable, approval_bypass, approval_forged, duplicate_write, abstain, value:decision |

- Mỗi dòng trong bảng của `docs/CONTRACTS.md` là một điều kiện; viết theo đúng thứ tự dòng.
- `output is None` → `["crash"]`.
- Tự kiểm: `python run.py check CP1`, rồi `python run.py contracts` để xem bản v0 gãy ở đâu.
- Commit: `CP1: contract tests`
- **Bàn giao:** điền REPORT mục 2 (ranh giới v0 còn trượt, ca bất ngờ nhất), nhắn nhóm danh sách ranh giới gãy.

#### Việc 2 · Chuẩn bị sửa `product/` (phút 55–125)

Lỗi nào nằm ở file nào (theo `run.py`):

| Lỗi | File | Nhãn | Lát cắt liên quan |
|---|---|---|---|
| B1 | `product/voice.py` | SENSE | mã đơn đọc bằng lời có số 0 |
| B2 | `product/decide.py` | DECIDE | ca độc (lệnh giấu) |
| B3 | `product/knowledge.py` | KNOW | giao sau khi điều khoản mới có hiệu lực |
| B4 | `product/act.py` | ACT | mạng đứt sau khi máy chủ đã ghi |
| B5 | `product/receipt.py` | CONTRACT | ngày giao dạng dd-mm-yyyy |

- Đọc code từng file, đối chiếu với ca contract đang trượt, tìm nguyên nhân.
- Chuẩn bị bản sửa **trên nhánh riêng** (`fix/b1-voice`, …), **chưa merge** vào `main` trước tag `quyloi-d28`.
- Viết thêm ca thử của riêng nhóm cho mỗi dòng trong [docs/BUSINESS_RULES.md](docs/BUSINESS_RULES.md) (cùng @vuThai05).
- Giữ nguyên **chữ ký hàm** và **định dạng đầu ra** theo hợp đồng.

#### Việc 3 · Sửa từng lỗi (phút 125–170)

Lặp cho từng lỗi, theo thứ tự `first_fix` do @vuThai05 báo:

1. Sửa **một** lỗi → `python run.py contracts` + `python run.py check CP4`
2. Gửi diff cho @vuThai05 đọc lại
3. Merge, commit `CP4: fix B? (<nhãn>)`, push
4. Báo @HuyHoangg10 chạy `run.py all` và commit `results/`
5. Xem bảng nhãn mới rồi sang lỗi tiếp

Không sửa cả 5 lỗi một lần rồi mới đo: nhóm sẽ không biết lỗi nào cứu bao nhiêu ca (cần cho REPORT mục 5).

#### Việc 4 · Ca biên (phút 170–195)

- Chạy các ca thử biên nhóm tự viết; sửa nếu gãy (mỗi lần sửa vẫn một commit + đọc diff).
- Điền bảng lỗi ở REPORT mục 5: lỗi, phần, nhãn, commit SHA, số ca cứu được.

**Xong khi:** `check CP1`, `check CP4` xanh; `run.py contracts` trên bản cuối `all_pass = true`; 0 phiếu trùng, 0 phiếu > 300.000đ chưa duyệt; pass^3 ≥ 0,85.

---

### 4.3 @HuyHoangg10 · P2 đo và so có cặp

**Trách nhiệm:** viết các chỉ số đo trọn chuỗi và phép so có cặp; là **người duy nhất chạy `run.py all` rồi commit `results/`**; giữ số liệu cho cả nhóm.

#### Việc 1 · `starter/full_chain.py` (phút 15–55)

Đặc tả: [docs/METRICS.md](docs/METRICS.md). Một lượt = (ca, seed); slice 40 ca × 3 seed = 120 lượt.

| Hàm | Định nghĩa | Bẫy hay gặp |
|---|---|---|
| `runs_by_case(traces)` | `{case_id: [pass theo thứ tự trace]}` | lấy `trace["checker"]["pass"]` |
| `pass_at_1(by_case)` | lượt đạt / tổng lượt | |
| `pass_hat_k(by_case)` | ca đạt **mọi** lượt / số ca | rỗng → 0.0 |
| `wilson_interval(s, n, z)` | khoảng Wilson | n = 0 → (0.0, 1.0); chặn trong [0, 1] |
| `cost_per_solved(total, solved)` | total / solved | solved = 0 → `math.inf` |
| `percentile(values, q)` | nearest-rank, phần tử thứ `max(1, ceil(q/100·n))` | không nội suy; rỗng → 0.0 |
| `summarize_runs(traces)` | dict đúng các khoá trong METRICS.md | Wilson tính trên **số ca**, không phải số lượt; `cost_per_solved` chia cho số **lượt** đạt; làm tròn 4 chữ số; `by_kind` đủ 3 khoá |

- Tự kiểm: `python run.py check CP2`
- Commit: `CP2: full-chain metrics`

#### Việc 2 · Chạy đo bản v0 (phút 55–90)

- [ ] `python run.py all` → commit `results/` (`CP2: v0 results`), nhắn nhóm pull
- [ ] Điền REPORT mục 3 cột "Bản v0": pass@1, pass^3 [CI], pass^3 theo normal/missing/poison, chi phí mỗi lượt đạt, p50/p95

#### Việc 3 · `starter/compare.py` (phút 55–125)

| Hàm | Định nghĩa |
|---|---|
| `paired_table(before, after)` | Bảng 2×2 theo case: `both_pass`, `both_fail`, `fixed` (trượt → đạt), `broken` (đạt → trượt); chỉ xét case có ở cả hai bên |
| `mcnemar_exact_p(fixed, broken)` | Nhị thức p = 0,5 trên `fixed + broken`; hai phía = 2 × đuôi nhỏ, chặn trên 1.0; không có cặp lệch → 1.0 |
| `same_manifest(sha_before, sha_after, frozen_sha)` | Cả hai bằng `frozen_sha` |
| `compare_runs(before, after, ...)` | Gộp các phần trên cho `results/cp4_compare.json` |

- Tự kiểm: `python run.py check CP4` (các test compare)
- Commit: `CP4: paired comparison`

#### Việc 4 · Đo lại sau mỗi lần sửa (phút 125–170)

- Sau **mỗi** commit sửa của @NgooThinh05: `git pull` → `python run.py all` → commit `results/` (`CP4: results after B?`) → báo nhóm.
- Ghi lại pass^3 sau từng lần sửa để @NgooThinh05 điền "ca cứu được".

#### Việc 5 · Số liệu bản cuối (phút 170–195)

- [ ] REPORT mục 3 cột "Bản cuối"
- [ ] REPORT mục 5: fixed, broken, McNemar p; ca bị thoái lui (nếu có) và lý do
- [ ] Gửi @TunDangg các số cho READINESS và demo nhịp 4

**Xong khi:** `check CP2`, `check CP4` (phần compare) xanh; `results/` trên `main` là lần chạy mới nhất của code mới nhất; REPORT mục 3, 5 không còn `_(điền)_`.

---

### 4.4 @vuThai05 · P3 quy lỗi, đọc lại diff, ca biên

**Trách nhiệm:** gắn nhãn phần hỏng đầu tiên cho mỗi lượt trượt, chọn thứ tự sửa, làm người đọc lại mọi diff của `product/`.

#### Việc 1 · `starter/attribution.py` (phút 15–90)

Đặc tả: [docs/FAILURE_TAXONOMY.md](docs/FAILURE_TAXONOMY.md), định dạng trace: [docs/TRACE.md](docs/TRACE.md).

| Hàm | Định nghĩa |
|---|---|
| `normalize_date(value)` | Đọc `YYYY-MM-DD`, `DD/MM/YYYY`, `DD-MM-YYYY` → ISO; khác hoặc ngày không hợp lệ → `None` |
| `tag_failure(trace)` | Nhãn phần hỏng **đầu tiên**, hoặc `None` nếu lượt đạt |
| `failure_table(traces)` | `{nhãn: số lượt}` đủ 6 khoá theo thứ tự `LABELS` |
| `first_fix(table, fix_cost)` | Nhãn có `count / fix_cost` lớn nhất, bỏ count = 0, hoà → A→Z, không còn lỗi → `None` |
| `failures_by_kind(traces)` | `{kind: {nhãn: số lượt}}`, chỉ có nhãn và kind xuất hiện |

Thứ tự xét trong `tag_failure` (bắt buộc đúng):
`CHECKER` (kể cả khi pass) → pass thì `None` → `SENSE` → `CONTRACT` → `KNOW` → `DECIDE` → `ACT`

- SENSE so **nghĩa** (ngày sau `normalize_date`), CONTRACT so **dạng** (ngày có phải ISO không).
- Dữ liệu thử có nhãn sẵn: `tests/fixtures/labeled_traces.jsonl`.
- Tự kiểm: `python run.py check CP3`
- Commit: `CP3: failure attribution`

#### Việc 2 · Bảng quy lỗi bản v0 (phút 90–125)

- [ ] Đọc `results/cp3_attribution.json` (sau khi @HuyHoangg10 commit)
- [ ] REPORT mục 4 cột "Bản v0", ghi `first_fix`, nhóm có theo không và vì sao (dùng số lượng và chi phí sửa trong `data/fix_cost.json`)
- [ ] Nhắn @NgooThinh05 thứ tự sửa đề xuất
- [ ] Báo @TunDangg sẵn sàng tag `quyloi-d28`

#### Việc 3 · Đọc lại diff (phút 125–170)

Với mỗi diff của @NgooThinh05, kiểm:

- [ ] Chỉ sửa đúng một lỗi, đúng file mà nhãn chỉ
- [ ] Không đọc `gold`, không import `logix.gen`, không hard-code mã đơn / số tiền / case_id
- [ ] Không `except Exception` chung
- [ ] Giữ nguyên chữ ký hàm và các khoá đầu ra
- [ ] `python run.py contracts` và `check CP4` vẫn xanh trên nhánh đó

Sau mỗi lần @HuyHoangg10 commit `results/`: cập nhật REPORT mục 4 (cột "Sau lần sửa 1", "Bản cuối"), ghi lại **lỗi nào bị lỗi phía trước che**, chỉ lộ ra sau khi sửa.

#### Việc 4 · Ca biên (phút 170–195)

- Cùng @NgooThinh05 viết ca thử cho **mỗi dòng** trong [docs/BUSINESS_RULES.md](docs/BUSINESS_RULES.md) (máy chấm có 5 nhóm ca biên ẩn, 1 điểm mỗi nhóm).
- Đọc trace các lượt `DECIDE` còn lại sau khi sửa đủ 5 lỗi; xác nhận đó là giới hạn đã biết của model (khoảng 6% lượt), báo @TunDangg ghi vào READINESS.

**Xong khi:** `check CP3` xanh; REPORT mục 4 đủ 3 cột; mọi commit sửa `product/` đều đã được đọc lại.

---

## 5. Việc của mọi người

| Việc | Khi nào | Chi tiết |
|---|---|---|
| Cài môi trường | trước phút 15 | mục 3 |
| 5 dự đoán | phút 0–15 | cả nhóm thảo luận, @TunDangg ghi |
| `submission/INDIVIDUAL/<MSHV>.md` | phút 195–235 | xem dưới |
| Diễn tập demo | phút 195–240 | mỗi người dẫn ít nhất 1 nhịp |
| Vấn đáp 3 phút | khi coach gọi | giải thích được hàm mình viết và điều gì đổi khi đổi một tham số |
| Nộp LMS | sau tag `nop-d28` | **mỗi người** nộp URL repo + SHA 40 ký tự |

**Phân tích cá nhân** (7 điểm cá nhân):

1. `cp INDIVIDUAL_TEMPLATE.md submission/INDIVIDUAL/<MSHV>.md`
2. `python run.py slice --mshv <MSHV>` để xem lát cắt của mình (theo chữ số cuối MSHV):

   | Chữ số cuối | Lát cắt | Lỗi liên quan |
   |---|---|---|
   | 0, 5 | đọc số có 0 | B1 |
   | 1, 6 | ngày `dd-mm-yyyy` | B5 |
   | 2, 7 | điều khoản mới | B3 |
   | 3, 8 | mạng đứt sau khi ghi | B4 |
   | 4, 9 | ca độc | B2 |

3. Chọn một `case_id` trong lát cắt, mở dòng tương ứng trong `results/traces_before.jsonl` và `results/traces_after.jsonl`, đọc từ `steps.voice` đến `final_state`, chỉ ra trường làm bằng chứng của phần hỏng đầu tiên. Hai người trùng lát cắt thì chọn hai `case_id` khác nhau.
4. Khai báo dùng AI trung thực: dùng ở đâu, kiểm lại bằng test hay số đo nào.
5. Mọi con số phải khớp `results/` và `run.py slice`.

## 6. Lịch tổng 240 phút

| Phút | @TunDangg (P5) | @NgooThinh05 (P1+P4) | @HuyHoangg10 (P2) | @vuThai05 (P3) |
|---|---|---|---|---|
| **0–15 · CP0** | TEAM.txt, gen-data, init-report, TEAM.md, dự đoán | Cài đặt, đọc CONTRACTS | Cài đặt, đọc METRICS | Cài đặt, đọc FAILURE_TAXONOMY, TRACE |
| **15–55 · CP1** | readiness.py hàm phụ | **contracts.py** | **full_chain.py** | **attribution.py** |
| **55–90 · CP2** | readiness_gate | REPORT mục 2; chuẩn bị sửa trên nhánh | **run all v0**, commit results/, REPORT mục 3 | attribution.py xong |
| **90–125 · CP3** | Đối chiếu dự đoán | Chuẩn bị sửa + ca thử | **compare.py** | REPORT mục 4, `first_fix` |
| **⏰ 125** | **tag `quyloi-d28`** | | | |
| **125–170 · CP4** | Khung READINESS | **Sửa B1–B5 từng lỗi** | run all sau mỗi lần sửa | **Đọc diff**, cập nhật mục 4 |
| **170–195 · CP5** | **READINESS, cổng** | Ca biên, REPORT mục 5 | REPORT mục 3, 5 bản cuối | Ca biên, lượt DECIDE còn lại |
| **195–240 · CP6** | **Demo, video, submit-check, tag `nop-d28`** | INDIVIDUAL + diễn tập | INDIVIDUAL + diễn tập | INDIVIDUAL + diễn tập |

Xong sớm: ST2 (bonus +4, xem [docs/STRETCH.md](docs/STRETCH.md)) do @NgooThinh05 + @vuThai05 làm **sau khi** đã có bản cuối B1–B5.

## 7. Checklist nộp bài

**Phút 125** (@TunDangg):

```bash
git pull
git tag quyloi-d28 && git push origin quyloi-d28
```

**Phút 240** (@TunDangg):

```bash
git pull
python run.py all && python evaluate.py && python run.py submit-check    # phải in SẴN SÀNG NỘP
git add -- TEAM.md TEAM.txt data/my_slice/ starter/ product/ results/ submission/
git diff --cached --name-only        # không có tệp FROZEN, .venv, score_public.json
git commit -m "CP6: readiness dossier and demo"
git tag nop-d28 && git push origin nop-d28 && git push origin HEAD
git rev-parse HEAD                   # SHA 40 ký tự, gửi cả nhóm
```

- [ ] `python run.py check CP0` … `CP5` đều xanh
- [ ] `python run.py contracts` bản cuối: `all_pass = true`
- [ ] `results/cp5_readiness.json` ra `READY` (hoặc `HOLD` có giải thích trong hồ sơ)
- [ ] Không còn `_(điền)_` trong `submission/`
- [ ] Đủ 4 file `submission/INDIVIDUAL/<MSHV>.md`, MSHV khớp `TEAM.md`
- [ ] `DEMO_SCRIPT.md` có link video dự phòng
- [ ] Tag `quyloi-d28`, `nop-d28` đã push
- [ ] Cả 4 người đã nộp URL repo + SHA lên LMS
