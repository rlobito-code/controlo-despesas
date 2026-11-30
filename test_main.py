import tempfile
import unittest
from pathlib import Path
from decimal import Decimal

from main import load_transactions, summarize


class FinanceTests(unittest.TestCase):
    def test_summary_totals(self):
        transactions = [
            {"data": "2026-01-01", "descricao": "Salário", "categoria": "Receitas", "valor": Decimal("1000")},
            {"data": "2026-01-02", "descricao": "Renda", "categoria": "Casa", "valor": Decimal("-400")},
            {"data": "2026-01-03", "descricao": "Comida", "categoria": "Alimentação", "valor": Decimal("-100")},
        ]
        report = summarize(transactions)
        self.assertEqual(report["income"], Decimal("1000"))
        self.assertEqual(report["expenses"], Decimal("500"))
        self.assertEqual(report["balance"], Decimal("500"))
        self.assertEqual(report["by_category"]["Casa"], Decimal("400"))

    def test_load_csv(self):
        content = "data,descricao,categoria,valor\n2026-01-01,Compra,Casa,-12.50\n"
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "movimentos.csv"
            path.write_text(content, encoding="utf-8")
            transactions = load_transactions(path)
        self.assertEqual(transactions[0]["valor"], Decimal("-12.50"))


if __name__ == "__main__":
    unittest.main()
