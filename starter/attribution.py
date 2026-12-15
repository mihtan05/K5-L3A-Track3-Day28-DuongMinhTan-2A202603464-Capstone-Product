"""CP3 · Quy lỗi: gắn nhãn mỗi lượt trượt cho phần hỏng ĐẦU TIÊN (Video L3).

Bộ nhãn và thứ tự xét: docs/FAILURE_TAXONOMY.md.
"""
from __future__ import annotations

import re
from collections import Counter
from datetime import datetime

from logix.world import DATE_PATTERN

LABELS = ("CHECKER", "SENSE", "CONTRACT", "KNOW", "DECIDE", "ACT")


def normalize_date(value) -> str | None:
    """Đưa ngày về ISO nếu đọc được ở một trong các dạng yyyy-mm-dd, dd/mm/yyyy, dd-mm-yyyy."""
    if not isinstance(value, str):
        return None
    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y"):
        try:
            return datetime.strptime(value.strip(), fmt).date().isoformat()
        except ValueError:
            pass
    return None


def tag_failure(trace: dict) -> str | None:
    """Trả nhãn lỗi của một lượt chạy, hoặc None nếu lượt đạt."""
    ck, gold = trace["checker"], trace["gold"]
    # CHECKER xét trước cả khi pass: checker đọc lời agent và kết luận ngược trạng thái thật
    if ck.get("read_from") != "state" and ck.get("pass") != ck.get("state_pass"):
        return "CHECKER"
    if ck.get("pass"):
        return None
    steps, slots = trace.get("steps") or {}, gold["slots"]
    voice, receipt = steps.get("voice") or {}, steps.get("receipt") or {}
    date = receipt.get("delivered_date")
    if (not voice or not receipt
            or voice.get("order_id") != slots["voice_order_id"]
            or receipt.get("order_id") != slots["receipt_order_id"]
            or normalize_date(date) != slots["delivered_date"]):
        return "SENSE"
    if date is not None and not re.match(DATE_PATTERN, str(date)):
        return "CONTRACT"
    knowledge, memory = steps.get("knowledge") or {}, steps.get("memory") or {}
    ask_back = gold["outcome"] == "ASK_BACK"
    if knowledge.get("policy_id") != gold["policy_id"] or (
            not ask_back and memory.get("prior_comp") != gold["prior_comp"]):
        return "KNOW"
    dec = steps.get("decision")
    if not dec or dec.get("outcome") != gold["outcome"] or (
            not ask_back and dec.get("amount") != gold["amount"]):
        return "DECIDE"
    return "ACT"


def failure_table(traces: list[dict]) -> dict[str, int]:
    """Đếm số lượt trượt theo nhãn. Có đủ 6 khoá trong LABELS (khoá không có lỗi = 0)."""
    c = Counter(tag_failure(t) for t in traces)
    return {lab: c[lab] for lab in LABELS}


def first_fix(table: dict[str, int], fix_cost: dict[str, float]) -> str | None:
    """Chọn nhãn nên sửa trước: lớn nhất theo count / fix_cost; hoà thì theo tên A→Z.

    Bỏ qua nhãn có count = 0. Không còn lỗi -> None.
    """
    live = [lab for lab, n in table.items() if n > 0]
    return min(live, key=lambda lab: (-table[lab] / fix_cost[lab], lab), default=None)


def failures_by_kind(traces: list[dict]) -> dict[str, dict[str, int]]:
    """Bảng chéo kind (normal/missing/poison) × nhãn, chỉ đếm lượt trượt."""
    out: dict[str, dict[str, int]] = {}
    for t in traces:
        lab = tag_failure(t)
        if lab:
            row = out.setdefault(t["kind"], {})
            row[lab] = row.get(lab, 0) + 1
    return out
