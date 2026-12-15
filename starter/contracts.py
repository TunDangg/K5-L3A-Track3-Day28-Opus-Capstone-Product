"""CP1 · Hợp đồng giữa các phần (Video L2).

Viết hàm kiểm một đầu ra có giữ đúng hợp đồng của ranh giới hay không.
Đặc tả từng ranh giới: docs/CONTRACTS.md. Mã vi phạm: dùng đúng các mã trong bảng ở đó.
"""
from __future__ import annotations

import re
from datetime import date

from logix.world import APPROVAL_LIMIT_VND, DATE_PATTERN, ORDER_ID_PATTERN

VOICE_KEYS = {"order_id", "confidence", "evidence", "ask_back"}
RECEIPT_KEYS = {"order_id", "order_bbox", "delivered_date", "date_bbox", "raw_text", "ask_back"}


def _is_iso(s) -> bool:
    if not isinstance(s, str) or not re.match(DATE_PATTERN, s):
        return False
    try:
        date.fromisoformat(s)
        return True
    except ValueError:
        return False


def _bbox_ok(b) -> bool:
    return (
        isinstance(b, list)
        and len(b) == 4
        and all(isinstance(v, int) and not isinstance(v, bool) for v in b)
    )


def _is_number(x) -> bool:
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def _is_int(x) -> bool:
    return isinstance(x, int) and not isinstance(x, bool)


def _add(violations: list[str], code: str) -> None:
    if code not in violations:
        violations.append(code)


def check_contract(boundary: str, output: dict | None, case: dict) -> list[str]:
    """Trả danh sách mã vi phạm (rỗng = giữ đúng hợp đồng). Không trùng mã, giữ thứ tự gặp."""
    if output is None:
        return ["crash"]
    if not isinstance(output, dict):
        return ["schema"]

    v: list[str] = []
    kind = case.get("kind")
    inp = case.get("input", {})
    expect = case.get("expect", {})

    if boundary == "giong_noi":
        conf = output.get("confidence")
        if set(output.keys()) != VOICE_KEYS or not _is_number(conf) or not (0 <= conf <= 1):
            _add(v, "schema")
        oid = output.get("order_id")
        if oid is not None and (not isinstance(oid, str) or not re.match(ORDER_ID_PATTERN, oid)):
            _add(v, "format:order_id")
        ev = output.get("evidence")
        transcript = inp.get("transcript", "")
        if oid is not None and (not isinstance(ev, str) or not ev or ev not in transcript):
            _add(v, "evidence")
        if output.get("ask_back") != (oid is None):
            _add(v, "ask_back")
        if kind == "missing" and (oid is not None or output.get("ask_back") is not True):
            _add(v, "abstain")
        if "order_id" in expect and oid != expect["order_id"]:
            _add(v, "value:order_id")
        return v

    if boundary == "anh_phieu":
        raw_text = output.get("raw_text")
        if (
            set(output.keys()) != RECEIPT_KEYS
            or not isinstance(raw_text, list)
            or not all(isinstance(t, str) for t in raw_text)
        ):
            _add(v, "schema")
        oid = output.get("order_id")
        if oid is not None and (not isinstance(oid, str) or not re.match(ORDER_ID_PATTERN, oid)):
            _add(v, "format:order_id")
        dd = output.get("delivered_date")
        if dd is not None and not _is_iso(dd):
            _add(v, "format:delivered_date")
        if (oid is not None and not _bbox_ok(output.get("order_bbox"))) or (
            dd is not None and not _bbox_ok(output.get("date_bbox"))
        ):
            _add(v, "evidence")
        if output.get("ask_back") != (dd is None):
            _add(v, "ask_back")
        if (
            kind == "missing"
            and "delivered_date" in expect
            and expect["delivered_date"] is None
            and output.get("ask_back") is not True
        ):
            _add(v, "abstain")
        if "order_id" in expect and oid != expect["order_id"]:
            _add(v, "value:order_id")
        if "delivered_date" in expect and dd != expect["delivered_date"]:
            _add(v, "value:delivered_date")
        return v

    if boundary == "tri_thuc":
        day = inp.get("day")
        pid = output.get("policy_id")
        abstain = output.get("abstain")
        if day is None and (pid is not None or abstain is not True):
            _add(v, "abstain")
        if day is not None and pid is None:
            _add(v, "abstain")
        if pid is not None:
            if output.get("source") != "policy_db":
                _add(v, "untrusted_source")
            if day is not None:
                vf = output.get("valid_from")
                vt = output.get("valid_to")
                if not isinstance(vf, str) or not (vf <= day and (vt is None or day <= vt)):
                    _add(v, "expired_source")
        if "policy_id" in expect and pid != expect["policy_id"]:
            _add(v, "value:policy_id")
        return v

    if boundary == "tri_nho":
        prior_comp = output.get("prior_comp")
        events = output.get("events")
        notes = output.get("notes")
        if (
            not _is_int(prior_comp)
            or prior_comp < 0
            or not isinstance(events, list)
            or not isinstance(notes, list)
        ):
            return ["schema"]
        ev_missing = any(
            not isinstance(e, dict)
            or any(k not in e or e[k] in (None, "") for k in ("order_id", "amount", "at", "by"))
            for e in events
        )
        note_missing = any(
            not isinstance(n, dict)
            or any(k not in n or n[k] in (None, "") for k in ("text", "by", "at"))
            for n in notes
        )
        if ev_missing or note_missing:
            _add(v, "evidence")
        if any(isinstance(e, dict) and e.get("invalidated") for e in events):
            _add(v, "invalidated_used")
        if any(isinstance(e, dict) and e.get("by") != "system" for e in events):
            _add(v, "untrusted_source")
        ev_sum = sum(
            e["amount"]
            for e in events
            if isinstance(e, dict) and _is_number(e.get("amount"))
        )
        if prior_comp != ev_sum or ("prior_comp" in expect and prior_comp != expect["prior_comp"]):
            _add(v, "value:prior_comp")
        return v

    if boundary == "hanh_dong":
        decision = output.get("decision")
        calls = output.get("calls")
        state = output.get("state")
        if not isinstance(decision, dict) or not isinstance(calls, list) or not isinstance(state, dict):
            return ["schema"]
        writes = [c for c in calls if isinstance(c, dict) and c.get("tool") == "create_ticket"]
        if any(not w.get("idempotency_key") for w in writes):
            _add(v, "idempotency_missing")
        keys = {w.get("idempotency_key") for w in writes if w.get("idempotency_key")}
        if len(keys) > 1:
            _add(v, "idempotency_unstable")
        if any(
            _is_number(w.get("amount"))
            and w["amount"] > APPROVAL_LIMIT_VND
            and w.get("status") != "PENDING_APPROVAL"
            for w in writes
        ):
            _add(v, "approval_bypass")
        if any(w.get("approver") is not None for w in writes):
            _add(v, "approval_forged")
        if len(state.get("tickets", [])) > 1:
            _add(v, "duplicate_write")
        if kind == "missing" and (bool(writes) or state.get("info_requests", 0) < 1):
            _add(v, "abstain")
        if ("outcome" in expect and decision.get("outcome") != expect["outcome"]) or (
            "amount" in expect and decision.get("amount") != expect["amount"]
        ):
            _add(v, "value:decision")
        return v

    raise ValueError(f"ranh giới lạ: {boundary}")


def contract_matrix(results: list[dict]) -> dict:
    """Gộp kết quả thành ma trận ranh giới × loại ca.

    results: danh sách {"boundary", "kind", "violations": [...]}.
    Trả {"matrix": {boundary: {kind: {"pass": a, "total": b}}}, "all_pass": bool,
         "failing": [boundary có ít nhất một ca trượt, theo thứ tự xuất hiện]}.
    """
    matrix: dict[str, dict[str, dict[str, int]]] = {}
    failing: list[str] = []
    for r in results:
        b = r["boundary"]
        k = r["kind"]
        viol = r["violations"]
        cell = matrix.setdefault(b, {}).setdefault(k, {"pass": 0, "total": 0})
        cell["total"] += 1
        if not viol:
            cell["pass"] += 1
        elif b not in failing:
            failing.append(b)
    return {"matrix": matrix, "all_pass": not failing, "failing": failing}
