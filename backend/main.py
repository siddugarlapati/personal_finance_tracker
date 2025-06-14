from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from datetime import datetime
import json
from typing import List, Optional
from pydantic import BaseModel

app = FastAPI(title="Personal Finance Dashboard API")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # React frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Data Models
class Transaction(BaseModel):
    id: Optional[int] = None
    date: datetime
    amount: float
    category: str
    description: str
    type: str  # "income" or "expense"

# In-memory storage (replace with database later)
transactions: List[Transaction] = []

@app.get("/")
async def read_root():
    return {"message": "Welcome to Personal Finance Dashboard API"}

@app.get("/transactions")
async def get_transactions():
    return transactions

@app.post("/transactions")
async def create_transaction(transaction: Transaction):
    transaction.id = len(transactions) + 1
    transactions.append(transaction)
    return transaction

@app.get("/transactions/summary")
async def get_summary():
    total_income = sum(t.amount for t in transactions if t.type == "income")
    total_expenses = sum(t.amount for t in transactions if t.type == "expense")
    balance = total_income - total_expenses
    
    # Category-wise expenses
    category_expenses = {}
    for t in transactions:
        if t.type == "expense":
            category_expenses[t.category] = category_expenses.get(t.category, 0) + t.amount
    
    return {
        "total_income": total_income,
        "total_expenses": total_expenses,
        "balance": balance,
        "category_expenses": category_expenses
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000) 