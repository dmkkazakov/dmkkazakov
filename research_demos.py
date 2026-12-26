"""Short numerical examples for dmkkazakov.com and dmkkazakov.ru.

Run with Python 3.10+ and no dependencies:
    python research_demos.py
For the last example, also pass the path to transactions.csv from
https://github.com/dmkkazakov/Robust-Graph-Based-Credit-Risk-Profiling
    python research_demos.py transactions.csv

Each key is an SSRN abstract ID. These are new teaching examples with
explicit assumptions, not the original experiments or bank performance.
Короткие учебные примеры с условными параметрами. Последний пример
использует синтетическую таблицу операций из репозитория выше.
"""
import csv
import json
import sys
from pathlib import Path


def saved_time(reports=900, minutes_saved=8, cancelled_hours=30, hourly_rate=2000):
    """7779818. Only cancelled contractor hours reduce this invoice."""
    hours = reports * minutes_saved / 60
    assert 0 <= cancelled_hours <= hours
    return dict(hours=hours, theoretical_rub=hours * hourly_rate,
                invoice_savings_rub=cancelled_hours * hourly_rate)


def delivery(sets=400, fee=100, carrier_gain=60000, bank_cost=30000):
    """7780899. Transfer per accepted set. All amounts in rubles."""
    transfer = sets * fee
    return dict(transfer=transfer, carrier_net=carrier_gain - transfer,
                bank_net=transfer - bank_cost, joint_net=carrier_gain - bank_cost)


def outage(hours=4, arrivals_per_hour=22, backup_per_hour=18, limit=20):
    """7741499. Constant hourly inflow and zero initial queue."""
    queue = hours * arrivals_per_hour
    remaining = max(0, queue - hours * backup_per_hour)
    return dict(no_backup=queue, with_backup=remaining, within_limit=remaining <= limit)


def elapsed(before=120, after=40, wait=14 * 24 * 60):
    """7741425. Minutes from request to delivery, including a fixed wait."""
    return dict(coding_minutes_saved=before - after, wait_minutes=wait,
                total_percent_saved=round(100 * (before - after) / (before + wait), 2))


def settlement(invoice=1_000_000, credit_saving_bp=100, fx_bp=70, reserve_bp=50):
    """7427278. One period and common invoice base, rates in basis points."""
    saved = invoice * credit_saving_bp / 10000
    costs = invoice * (fx_bp + reserve_bp) / 10000
    return dict(credit_savings=saved, settlement_costs=costs, net_saved=saved - costs)


def routing(requests=(700000, 1000000, 1300000), limit=1000000):
    """7428380. Routing only. Never an actual lending decision."""
    log = [dict(amount=r, rule="v1", route="review" if r > limit else "standard")
           for r in requests]
    return dict(requests=len(log), review=sum(r["route"] == "review" for r in log), log=log)


def visibility(path):
    """6501604. Count rows lost when hiding flagged synthetic transactions."""
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        flags = [int(row["hidden_channel"]) for row in csv.DictReader(stream)]
    assert set(flags) <= {0, 1}
    return dict(total=len(flags), hidden=sum(flags), visible=len(flags) - sum(flags))


if __name__ == "__main__":
    results = {7779818: saved_time(), 7780899: delivery(), 7741499: outage(),
               7741425: elapsed(), 7427278: settlement(), 7428380: routing()}
    if len(sys.argv) > 1:
        results[6501604] = visibility(sys.argv[1])
    print(json.dumps(results, indent=2))
