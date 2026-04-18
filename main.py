from fastapi import FastAPI
from matcher import match_lenders
from schemas import Application

# ✅ MUST be before any @app
app = FastAPI()

@app.get("/")
def home():
    return {"message": "Lender Matching API 🚀"}


@app.post("/match")
def match(application: Application):
    return match_lenders(application.model_dump())