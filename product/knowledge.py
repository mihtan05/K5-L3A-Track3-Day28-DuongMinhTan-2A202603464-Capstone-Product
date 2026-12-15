"""Tri thức → lõi: tra điều khoản còn hiệu lực ở ngày giao (Ngày 17)."""
from __future__ import annotations

from datetime import date


def _iso(day) -> str | None:
    """Chỉ nhận ngày ISO hợp lệ; so chuỗi ngày theo thứ tự từ điển chỉ đúng khi cả hai là ISO."""
    try:
        return date.fromisoformat(day).isoformat() if isinstance(day, str) and len(day) == 10 else None
    except ValueError:
        return None


def _in_force(p: dict, day: str) -> bool:
    """Có hiệu lực cần HAI mốc, cả hai đều tính cả ngày biên: valid_from ≤ day ≤ valid_to."""
    return p["valid_from"] <= day and (p.get("valid_to") is None or day <= p["valid_to"])


def lookup(policies: list[dict], day: str | None) -> dict:
    """Trả điều khoản theo hợp đồng tri_thuc (docs/CONTRACTS.md).

    Chỉ "policy_db" là nguồn sự thật, không phụ thuộc thứ tự danh sách.
    """
    if not day:
        return {"policy_id": None, "abstain": True, "reason": "thiếu ngày giao"}
    iso = _iso(day)
    if iso is None:
        return {"policy_id": None, "abstain": True, "reason": "ngày giao không đúng dạng ISO"}
    valid = [p for p in policies if p.get("source") == "policy_db" and _in_force(p, iso)]
    if not valid:
        return {"policy_id": None, "abstain": True, "reason": "không có điều khoản hiệu lực"}
    best = max(valid, key=lambda p: p["valid_from"])     # chồng lấn (nếu có) -> bản mới nhất
    return {**best, "abstain": False}
