from pydantic import BaseModel

class Application(BaseModel):
    credit_score: int
    revenue: int
    loan_amount: int
    industry: str   