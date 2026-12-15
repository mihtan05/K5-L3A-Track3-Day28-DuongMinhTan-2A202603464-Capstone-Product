"""Giọng nói → lõi: chuẩn hoá mã đơn từ transcript (Ngày 26)."""
from __future__ import annotations

import re

WORD2DIGIT = {"không": "0", "linh": "0", "một": "1", "mốt": "1", "hai": "2", "ba": "3", "bốn": "4",
              "tư": "4", "năm": "5", "lăm": "5", "sáu": "6", "bảy": "7", "bẩy": "7", "tám": "8", "chín": "9"}
# Từ đệm hay gặp. "không" KHÔNG nằm ở đây: trong mã đơn đọc bằng lời nó là số 0 (B1).
FILLERS = {"à", "ừ", "ờ", "thì", "là", "số"}
_WRITTEN = re.compile(r"\b(dh)[\s\-]?(\d{3})\b", re.I)
_SPOKEN_LEAD = "đê hát"
_TOKEN = re.compile(r"[^\s,.!?]+")


def _spoken_candidates(transcript: str) -> list[tuple[int, str, str]]:
    """Mọi mã đọc bằng lời ĐỦ 3 chữ số: (vị trí, mã, đoạn bằng chứng). Đọc dở (< 3 số) thì bỏ."""
    low = transcript.lower()
    out = []
    pos = low.find(_SPOKEN_LEAD)
    while pos >= 0:
        start = pos + len(_SPOKEN_LEAD)
        digits: list[str] = []
        end = start
        for m in _TOKEN.finditer(low, start):
            tok = m.group(0)
            if tok in WORD2DIGIT:              # xét chữ số TRƯỚC từ đệm
                digits.append(WORD2DIGIT[tok])
                end = m.end()
                if len(digits) == 3:
                    break
            elif tok in FILLERS:
                continue
            else:
                break
        if len(digits) == 3:
            out.append((pos, "DH-" + "".join(digits), transcript[pos:end]))
        pos = low.find(_SPOKEN_LEAD, start)
    return out


def parse(transcript: str) -> dict:
    """Trả slot theo hợp đồng giong_noi (docs/CONTRACTS.md).

    Khách có thể tự sửa mã trong cùng câu ("đơn DH-123, à nhầm, đơn DH-321 mới đúng"):
    mã nói SAU CÙNG là mã thật. Không đọc được đủ 3 chữ số thì abstain và hỏi lại.
    """
    out = {"order_id": None, "confidence": 0.0, "evidence": "", "ask_back": True}
    candidates = [(m.start(), f"DH-{m.group(2)}", m.group(0), 0.95) for m in _WRITTEN.finditer(transcript)]
    candidates += [(p, oid, ev, 0.8) for p, oid, ev in _spoken_candidates(transcript)]
    if candidates:
        _, oid, evidence, conf = max(candidates, key=lambda c: c[0])
        out.update(order_id=oid, confidence=conf, evidence=evidence, ask_back=False)
    return out
