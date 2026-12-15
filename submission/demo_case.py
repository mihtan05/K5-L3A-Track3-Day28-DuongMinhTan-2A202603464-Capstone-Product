"""Chạy một ca của slice trên bản v0 và bản hiện tại: python submission/demo_case.py C-021 [seed]"""
import sys
from pathlib import Path

LAB = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LAB))
sys.stdout.reconfigure(encoding="utf-8")

from logix.gen import load_slice  # noqa: E402
from logix.harness import load_parts, run_case  # noqa: E402


def show(title: str, t: dict) -> None:
    s = t["steps"]
    print(f"\n=== {title} ===")
    print(f"  giọng nói  : {s['voice']['order_id']}   bằng chứng: \"{s['voice']['evidence']}\"")
    print(f"  ảnh phiếu  : {s['receipt']['order_id']}   ngày giao: {s['receipt']['delivered_date']}")
    print(f"  điều khoản : {s['knowledge']['policy_id']}")
    print(f"  trí nhớ    : đã bồi thường {s['memory']['prior_comp']:,}đ")
    print(f"  quyết định : {s['decision']['outcome']}  {s['decision']['amount']:,}đ")
    for i, r in enumerate(s["tool_requests"], 1):
        print(f"  lần gửi {i}  : khoá {r['idempotency_key']}")
    tickets = t["final_state"]["tickets"]
    print(f"  MÁY CHỦ    : {len(tickets)} phiếu")
    for k in tickets:
        print(f"               {k['ticket_id']}  {k['amount']:,}đ  {k['status']}  người duyệt: {k['approver']}")
    c = t["checker"]
    print(f"  CHECKER    : {'ĐẠT' if c['pass'] else 'TRƯỢT - ' + '; '.join(c['reasons'])}")


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 11
    pack = load_slice(LAB / "data" / "my_slice")
    case = next((c for c in pack["cases"] if c["case_id"] == sys.argv[1]), None)
    if case is None:
        print(f"Không có ca {sys.argv[1]} trong slice")
        return 2
    print(f"Ca {case['case_id']}, seed {seed}, lỗi mạng: {case['fault'] or 'không'}")
    print(f"Khách nói : {case['voice']['transcript']}")
    print("Ảnh phiếu : " + " | ".join(b["text"] for b in case["receipt"]["blocks"]))
    show("BẢN v0", run_case(case, pack["world"], seed, load_parts("baseline.product_v0")))
    show("BẢN HIỆN TẠI", run_case(case, pack["world"], seed, load_parts("product")))
    return 0


if __name__ == "__main__":
    sys.exit(main())
