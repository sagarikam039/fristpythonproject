from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Payment API Running"}

@app.get("/validate-payment/{amount}")
def validate_payment(amount: int):

    if amount > 0:
        return {
            "status": "SUCCESS",
            "message": "Valid Payment"
        }

    else:
        return {
            "status": "FAILED",
            "message": "Invalid Payment Amount"
        }