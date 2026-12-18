"""월별·증권사별 매매 보고서."""


def build_monthly_report(trades):
    """(월, 증권사)별 매매 요약을 반환한다.

    반환 형식: [{"month": "2025-03", "broker": "kiwoom",
                 "trade_count": 4, "buy_amount": 3020000,
                 "sell_amount": 1125000, "fees": 1560}, ...]
    """
    groups = {}
    for trade in trades:
        month = trade["date"][:7]
        key = (month, trade["broker"])
        if key not in groups:
            groups[key] = {
                "month": month, "broker": trade["broker"], "trade_count": 0,
                "buy_amount": 0, "sell_amount": 0, "fees": 0,
            }

        report = groups[key]
        report["trade_count"] += 1
        amount = trade["qty"] * trade["price"]
        if trade["side"] == "BUY":
            report["buy_amount"] += amount
        else:
            report["sell_amount"] += amount
        report["fees"] += trade["fee"]

    return [groups[key] for key in sorted(groups)]
