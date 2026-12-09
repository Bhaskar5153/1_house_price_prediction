from contextlib import asynccontextmanager

import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel, Field

from .predictions import load_model, predict_prices


app = FastAPI(title="House Price Prediction Service")

model, feature_colums = load_model()

class HouseInput(BaseModel):
    area: float = Field(gt=0, alias="Area")
    bedrooms: int = Field(gt=0, alias="No. of Bedrooms")
    resale: int = Field(ge=0, le=1, alias="Resale")
    city: str = Field(min_length=1, alias="City")
    city_location: str = Field(min_length=1, alias="CityLocation")
    log_area: float = Field(gt=0, alias="LogArea")
    area_per_bedroom: float = Field(gt=0, alias="AreaPerBedroom")
    amenity_count: int = Field(ge=0, alias="AmenityCount")






@app.post("/predict")
def predict(house: HouseInput):
    data = pd.DataFrame(
        [house.model_dump(by_alias=True)]
    )

    prediction = predict_prices(data, model, feature_colums)

    return {
        "predicted_price": float(prediction[0])
    }


