import unittest
from fastapi.testclient import TestClient
from main import app, transactions

class DashboardTests(unittest.TestCase):
    def setUp(self):
        transactions.clear()
        self.client = TestClient(app)
        self.expense = {"date":"2026-01-01", "amount":"0.10", "category":"Synthetic", "description":"Example", "type":"expense"}

    def tearDown(self):
        transactions.clear()
        self.client.close()

    def test_empty_summary(self):
        self.assertEqual(self.client.get("/transactions/summary").json(), {"total_income":0,"total_expenses":0,"balance":0,"category_expenses":{}})

    def test_decimal_summary_and_server_ids(self):
        first = self.client.post("/transactions", json={**self.expense, "id":99})
        self.assertEqual(first.status_code, 200)
        self.assertEqual(first.json()["id"], 1)
        self.assertEqual(self.client.post("/transactions", json={**self.expense, "amount":"0.20"}).json()["id"], 2)
        self.client.post("/transactions", json={**self.expense, "amount":"1", "type":"income"})
        self.assertEqual(self.client.get("/transactions/summary").json(), {"total_income":1,"total_expenses":0.3,"balance":0.7,"category_expenses":{"Synthetic":0.3}})
        self.assertEqual(len(self.client.get("/transactions").json()), 3)

    def test_validation(self):
        for key, value in (("amount", "-1"), ("amount", "NaN"), ("amount","0"), ("amount","0.123"), ("type","other"), ("category","   "), ("date","bad")):
            with self.subTest(key=key, value=value):
                self.assertEqual(self.client.post("/transactions", json={**self.expense, key:value}).status_code,422)
        self.assertEqual(self.client.get("/transactions").json(), [])

    def test_browser_preflight(self):
        response = self.client.options("/transactions", headers={"Origin":"http://localhost:5173","Access-Control-Request-Method":"POST","Access-Control-Request-Headers":"content-type"})
        self.assertEqual(response.status_code,200)
        self.assertEqual(response.headers["access-control-allow-origin"],"http://localhost:5173")

if __name__ == "__main__":
    unittest.main()
