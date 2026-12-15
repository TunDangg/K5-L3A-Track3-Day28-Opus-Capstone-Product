"""Giọng nói → lõi: chuẩn hoá mã đơn từ transcript (Ngày 26)."""
from __future__ import annotations

import re

WORD2DIGIT = {"không": "0", "linh": "0", "một": "1", "mốt": "1", "hai": "2", "ba": "3", "bốn": "4",
              "tư": "4", "năm": "5", "lăm": "5", "sáu": "6", "bảy": "7", "bẩy": "7", "tám": "8", "chín": "9"}
FILLERS = {"à", "ừ", "ờ", "thì", "là", "số"}
CONNECTORS = FILLERS | {"đơn", "mã", "phải", "mới", "đúng", "ra", "nhé", "nha", "ạ"}
_WRITTEN = re.compile(r"\b(dh)[\s\-]?(\d{3})\b", re.I)
_SPOKEN_PREFIX = re.compile(r"đê\s+hát", re.I)
_CORRECTION_CUE = re.compile(
    r"(?:nhầm|lộn|xin\s+lỗi|không\s+phải|à\s+không(?=\s*[,.;…!?]|\s+phải\b)"
    r"|đúng\s+ra|mới\s+đúng|ý\s+tôi\s+là|sửa\s+lại|đổi\s+thành)",
    re.I,
)
_SENTENCE_END = re.compile(r"(?<!\.)[!?]|(?<!\.)\.(?!\.)")
_TOKEN = re.compile(r"[^\s,.!?;:…]+")
_BARE_3DIGITS = re.compile(r"^\d{3}$")


def _read_spoken_digits(transcript: str, start: int, allow_connectors: bool = False) -> tuple[int, int, str] | None:
    """Đọc đúng 3 chữ số từ vị trí `start`. Trả `(first_start, last_end, digits)` hoặc None."""
    skip = CONNECTORS if allow_connectors else FILLERS
    digits: list[str] = []
    first_start: int | None = None
    last_end = start
    for tm in _TOKEN.finditer(transcript, start):
        tok = tm.group(0).lower()
        if not digits and tok in skip:
            continue
        if digits and tok in FILLERS:
            continue
        if not digits and _BARE_3DIGITS.match(tok):
            return tm.start(), tm.end(), tok
        if tok in WORD2DIGIT:
            if first_start is None:
                first_start = tm.start()
            digits.append(WORD2DIGIT[tok])
            last_end = tm.end()
        elif len(tok) == 1 and tok.isdigit():
            if first_start is None:
                first_start = tm.start()
            digits.append(tok)
            last_end = tm.end()
        else:
            break
        if len(digits) == 3:
            assert first_start is not None
            return first_start, last_end, "".join(digits)
    return None


def _collect_corrections(transcript: str, pos: int, candidates: list[tuple[int, str, float, str]]) -> None:
    """Theo sau một mã đơn, bắt thêm các lần khách tự sửa mã bằng lời (không lặp lại 'đê hát')."""
    while True:
        sent_end = _SENTENCE_END.search(transcript, pos)
        limit = sent_end.start() if sent_end else len(transcript)
        cue = _CORRECTION_CUE.search(transcript, pos, limit)
        if not cue:
            break
        res = _read_spoken_digits(transcript, cue.end(), allow_connectors=True)
        if res is None:
            pos = cue.end()
            continue
        c_start, c_end, digits = res
        candidates.append((c_start, f"DH-{digits}", 0.8, transcript[c_start:c_end]))
        pos = c_end


def parse(transcript: str) -> dict:
    """Trả slot theo hợp đồng giong_noi (docs/CONTRACTS.md)."""
    out = {"order_id": None, "confidence": 0.0, "evidence": "", "ask_back": True}
    candidates: list[tuple[int, str, float, str]] = []

    for m in _WRITTEN.finditer(transcript):
        candidates.append((m.start(), f"DH-{m.group(2)}", 0.95, m.group(0)))
        _collect_corrections(transcript, m.end(), candidates)

    for hm in _SPOKEN_PREFIX.finditer(transcript):
        res = _read_spoken_digits(transcript, hm.end(), allow_connectors=False)
        if res is not None:
            _, last_end, digits = res
            span = transcript[hm.start():last_end]
            candidates.append((hm.start(), f"DH-{digits}", 0.8, span))
            _collect_corrections(transcript, last_end, candidates)
        else:
            _collect_corrections(transcript, hm.end(), candidates)

    if candidates:
        _, order_id, confidence, evidence = max(candidates, key=lambda c: c[0])
        out.update(order_id=order_id, confidence=confidence, evidence=evidence, ask_back=False)
    return out
