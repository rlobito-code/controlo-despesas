#!/usr/bin/env python3
"""Analisa movimentos financeiros num ficheiro CSV."""

import argparse
import csv
from collections import defaultdict
from decimal import Decimal, InvalidOperation
from pathlib import Path


REQUIRED_COLUMNS = {"data", "descricao", "categoria", "valor"}


def load_transactions(csv_path):
    transactions = []
    with Path(csv_path).open("r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        if not reader.fieldnames or not REQUIRED_COLUMNS.issubset(reader.fieldnames):
            missing = REQUIRED_COLUMNS - set(reader.fieldnames or [])
            raise ValueError(f"Colunas em falta no CSV: {', '.join(sorted(missing))}")

        for line_number, row in enumerate(reader, start=2):
            try:
                amount = Decimal(row["valor"].strip().replace(",", "."))
            except (InvalidOperation, AttributeError):
                raise ValueError(f"Valor inválido na linha {line_number}: {row.get('valor')!r}")

            transactions.append({
                "data": (row.get("data") or "").strip(),
                "descricao": (row.get("descricao") or "").strip(),
                "categoria": (row.get("categoria") or "Sem categoria").strip() or "Sem categoria",
                "valor": amount,
            })
    return transactions


def summarize(transactions):
    income = sum((t["valor"] for t in transactions if t["valor"] > 0), Decimal("0"))
    expenses = sum((t["valor"] for t in transactions if t["valor"] < 0), Decimal("0"))
    by_category = defaultdict(lambda: Decimal("0"))

    for transaction in transactions:
        if transaction["valor"] < 0:
            by_category[transaction["categoria"]] += abs(transaction["valor"])

    largest = sorted(transactions, key=lambda t: abs(t["valor"]), reverse=True)[:10]
    return {
        "income": income,
        "expenses": abs(expenses),
        "balance": income + expenses,
        "by_category": dict(sorted(by_category.items(), key=lambda item: item[1], reverse=True)),
        "largest": largest,
    }


def euro(value):
    return f"{value:,.2f} €".replace(",", "X").replace(".", ",").replace("X", ".")


def print_report(report):
    print("\n=== RESUMO FINANCEIRO ===")
    print(f"Receitas:  {euro(report['income'])}")
    print(f"Despesas:  {euro(report['expenses'])}")
    print(f"Saldo:     {euro(report['balance'])}")

    print("\n=== DESPESAS POR CATEGORIA ===")
    if report["by_category"]:
        for category, amount in report["by_category"].items():
            print(f"{category:<22} {euro(amount):>14}")
    else:
        print("Não foram encontradas despesas.")

    print("\n=== MOVIMENTOS DE MAIOR VALOR ===")
    for item in report["largest"]:
        print(f"{item['data']} | {item['descricao'][:30]:<30} | {euro(item['valor'])}")


def main():
    parser = argparse.ArgumentParser(description="Analisa movimentos financeiros em CSV.")
    parser.add_argument("ficheiro", help="Caminho para o ficheiro CSV")
    args = parser.parse_args()

    try:
        transactions = load_transactions(args.ficheiro)
        if not transactions:
            print("O ficheiro não contém movimentos.")
            return
        print_report(summarize(transactions))
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
