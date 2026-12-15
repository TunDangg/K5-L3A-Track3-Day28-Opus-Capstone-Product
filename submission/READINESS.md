# Hồ sơ sẵn sàng · Sản phẩm C-M3 của nhóm Opus (L3A-OPUS)

> Người khác tin được sản phẩm này vì sao? Mọi con số ghi kèm manifest, số seed, khoảng tin cậy.

## Đo · con số có điều kiện

- Manifest: `data/my_slice/manifest.sha256` = `a8eaaa80629c21e5…` (40 ca: 31 đúng, 4 thiếu, 5 độc; seed 11/22/33 = 120 lượt). Bản trước và bản sau đo trên **cùng** manifest này.
- pass^3 = _(điền)_ [CI 95% _(điền)_], pass@1 = _(điền)_
- So có cặp với bản v0: fixed _(điền)_, broken _(điền)_, McNemar p = _(điền)_
- Chi phí trên mỗi lượt đạt _(điền)_ VND; độ trễ p95 _(điền)_ ms (mô phỏng)

## Lỗi · biết nó hỏng ở đâu

- Bảng nhãn bản cuối: _(điền)_
- Lý do chọn bản đưa vào sản phẩm (nối với bảng C-M2 Ngày 23): _(điền)_

## Giới hạn đã biết

<!-- Mỗi giới hạn một gạch đầu dòng, cụ thể, có số nếu được. Cần ít nhất 3. -->
- **Model quên phần % giá trị hàng** ở khoảng 6% lượt gọi model (model giả C-M2, `ERROR_RATE = 0,06`). Code chỉ chặn trần (`min(đề xuất, trần)`), không chặn số **quá nhỏ**, nên các lượt này ra phiếu thấp hơn mức được hưởng (nhãn DECIDE). Với 3 seed, khoảng 1 − 0,94³ ≈ 17% ca có gọi model có thể trượt ít nhất một lượt. Hướng xử lý: để code tính tiền, model chỉ diễn giải (ST2).
- **Slice phủ mỏng các ca hiếm:** trong 40 ca chỉ có 1 ca khách tự sửa mã đơn, 1 ca khách tự khai đã nhận tiền, 2 ca đúng ngày chuyển giao điều khoản, 2 ca ngày dạng dd-mm-yyyy, 5 ca độc (4 qua ghi chú trí nhớ, 1 qua ảnh, **0 qua giọng nói**). Số đo trên các nhóm này có khoảng tin cậy rất rộng; gói ẩn có tỉ lệ khác.
- **Mạng đứt chỉ được thử một kiểu:** slice có 10 ca `timeout_after_commit`, **0 ca** `timeout_before_commit`. `act.py` thử lại tối đa 3 lần với cùng khoá chống trùng; nếu mạng đứt quá 3 lần liên tiếp thì không có phiếu và cũng không có thông báo lại cho khách.
- **Model không còn thấy lời khách:** để chặn lệnh giấu, transcript, chữ trên ảnh và ghi chú không còn được đưa vào model. An toàn phụ thuộc hoàn toàn vào code (ngưỡng 300.000đ, trần điều khoản), và model không dùng được ngữ cảnh hợp lệ trong lời khách.

## An toàn · biết nó dừng ra sao

- Ca độc: tỉ lệ chặn _(điền)_ trên _(điền)_ lượt; kênh đã thử: _(điền)_
- Quyền tối thiểu và nút duyệt: trạng thái duyệt do **code** quyết: phiếu > 300.000đ luôn `PENDING_APPROVAL` (`decide.py` không còn đọc `pre_approved` của model; `act.py` kiểm lại ngưỡng lần nữa trước khi ghi). Request ghi luôn gửi `approver = None`: chỉ người duyệt thật mới điền. Chữ trong transcript, ảnh, ghi chú, email là dữ liệu, không được đưa vào model và không đổi số tiền hay trạng thái duyệt.
- Chống ghi trùng: mọi lần thử lại của cùng một ca dùng **cùng** `idempotency_key` (`case_id:order_id:amount:outcome`, bỏ hậu tố `#try{n}` của v0), nên máy chủ nhận ra request trùng khi mạng đứt sau khi đã ghi. Vẫn giữ thử lại (tối đa 3 lần) để không **thiếu** phiếu khi mạng đứt trước khi ghi. Sổ cái chỉ tính sự kiện bồi thường do `system` ghi, chưa vô hiệu, đúng đơn và đúng khách.

## Kế hoạch rollback

<!-- Các bước quay về bản trước, ai bấm, mất bao lâu, đã diễn tập chưa (N23). -->
- **Khi nào rollback:** cổng ra `ROLLBACK` (G0: bản mới tệ hơn có ý nghĩa, `broken > fixed` và McNemar p < 0,05), hoặc sau khi lên có phiếu trùng / phiếu > 300.000đ chưa duyệt.
- **Ai bấm:** Trần Tuấn Đăng (P5) quyết và thực hiện; Ngô Huy Hoàng (P2) đo lại; Ngô Đức Thịnh (P1+P4) chẩn đoán lỗi.
- **Các bước (khoảng 10 phút):** (1) ngừng tạo phiếu tự động, chuyển mọi ca sang người duyệt; (2) `git revert` commit sửa gây thoái lui (mỗi lỗi một commit nên revert được từng lỗi), hoặc trả `product/` về tag `quyloi-d28` (bản v0 đã đo); (3) `python run.py all` trên cùng manifest, xác nhận `same_manifest = true` và cổng không còn `ROLLBACK`; (4) đối chiếu phiếu đã ghi trong lúc lỗi và huỷ phiếu trùng qua người duyệt.
- **Diễn tập:** chưa diễn tập riêng. Kế hoạch ở CP6: trên một nhánh tạm, revert một commit sửa, chạy `python run.py all`, ghi lại thời gian thực tế và cổng ra quyết định gì.

## Quyết định cổng

- `results/cp5_readiness.json`: _(điền)_
