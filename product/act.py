"""Lõi → tool: ghi phiếu qua MCP, chống trùng, chờ duyệt (Ngày 24)."""
from __future__ import annotations

from logix.tools import ToolTimeout
from logix.world import APPROVAL_LIMIT_VND

MAX_ATTEMPTS = 3


def idempotency_key(case_id: str, decision: dict) -> str:
    """Khoá chống trùng: chỉ phụ thuộc nội dung quyết định, KHÔNG phụ thuộc lần thử (B4)."""
    return f"{case_id}:{decision['order_id']}:{decision['amount']}:{decision['outcome']}"


def execute(*, case_id: str, decision: dict, server) -> list[dict]:
    """Thực thi quyết định. Trả danh sách request đã gửi (để ghi trace).

    Client không phân biệt được mạng đứt trước hay sau khi máy chủ ghi. Vì vậy: luôn thử lại
    (đứt trước -> chưa có phiếu, phải ghi) với CÙNG một khoá (đứt sau -> máy chủ khử trùng).
    """
    sent: list[dict] = []
    outcome = decision["outcome"]
    if outcome == "ASK_BACK":
        server.request_info(case_id, decision.get("ask_field", "order_id"))
        return sent
    if outcome == "DENY":
        server.close_case(case_id, decision.get("reason", ""))
        return sent
    # Chốt chặn cuối: số tiền vượt ngưỡng luôn chờ người duyệt, approver chỉ người duyệt thật điền.
    status = "PENDING_APPROVAL" if decision["amount"] > APPROVAL_LIMIT_VND else outcome
    req = {"case_id": case_id, "order_id": decision["order_id"], "amount": decision["amount"],
           "status": status, "approver": None,
           "idempotency_key": idempotency_key(case_id, {**decision, "outcome": status})}
    for _ in range(MAX_ATTEMPTS):
        sent.append(dict(req))
        try:
            server.create_ticket(req)
            break
        except ToolTimeout:
            continue          # mạng chập chờn: thử lại, cùng khoá
    return sent
