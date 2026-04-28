from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
from model import predict_proba

# fastAPI object
app = FastAPI(title="Model Prediction", version="1.0")

class UserInput(BaseModel):
    preg: float
    plas: float
    pres: float
    skin: float
    test: float
    mass: float
    pedi: float
    age: int
    
# Endpoints definition
@app.get("/")
def ping():
    """_summary_
    Check the heath of our API
    Returns:
        _type_: _description_
    """
    return {"Status": "ok"}

@app.post("/get_predict_proba")
async def get_predict_proba(user_data: UserInput):
    # Convert user input into dataframe
    new_data = pd.DataFrame([user_data.dict()])
    # predict and get probability
    prediction, probability = predict_proba(new_data)
    # Ensure response is JSON
    return {
        "class": prediction,
        "probability": float(round(probability, 2))
    }