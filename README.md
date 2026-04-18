# Lender Matching System 🚀

## 📌 Overview
This project is a backend system that evaluates business loan applications and matches them with lenders based on predefined credit policies.

The system is designed to be simple, extensible, and easy to maintain.

---

## ⚙️ Tech Stack
- Python
- FastAPI
- Pydantic
- Uvicorn

---

## 🧠 How It Works

Each lender defines a set of rules (credit policies), such as:
- Minimum credit score
- Minimum revenue
- Maximum loan amount
- Allowed industries

The system evaluates each application against these rules and determines:
- ✅ Approved lenders
- ❌ Rejected lenders (with reasons)

---

## 🔧 API Endpoint

### POST `/match`

#### Example Request:
```json
{
  "credit_score": 700,
  "revenue": 80000,
  "loan_amount": 40000,
  "industry": "technology"
}