"""Local-only, synthetic-data finance dashboard prototype."""
from datetime import date
from decimal import Decimal
from typing import Annotated, Literal

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field, StringConstraints

app = FastAPI(title="Personal Finance Dashboard API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)

class TransactionInput(BaseModel):
    date: date
    amount: Decimal = Field(gt=0, max_digits=10, decimal_places=2, allow_inf_nan=False)
    category: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=80)]
    description: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=240)]
    type: Literal["income", "expense"]

# Deliberately ephemeral and shared within one process. Not a personal data store.
transactions: list[TransactionInput] = []

@app.get("/")
async def read_root():
    return {"message": "Finance Dashboard API — local synthetic-data demo"}

def serialize(transaction, transaction_id):
    return {**transaction.model_dump(mode="json"), "amount": float(transaction.amount), "id": transaction_id}

@app.get("/transactions")
async def get_transactions():
    return [serialize(t, i) for i, t in enumerate(transactions, 1)]

@app.post("/transactions")
async def create_transaction(transaction: TransactionInput):
    transactions.append(transaction)
    return serialize(transaction, len(transactions))

@app.get("/transactions/summary")
async def get_summary():
    income = sum((t.amount for t in transactions if t.type == "income"), Decimal("0"))
    expenses = sum((t.amount for t in transactions if t.type == "expense"), Decimal("0"))
    categories = {}
    for t in transactions:
        if t.type == "expense":
            categories[t.category] = categories.get(t.category, Decimal("0")) + t.amount
    return {
        "total_income": float(income),
        "total_expenses": float(expenses),
        "balance": float(income - expenses),
        "category_expenses": {k: float(v) for k, v in categories.items()},
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
