
from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd

app = FastAPI(
    title="Makine Arızası Tahmin API",
    description="Makine verilerinden arıza tahmini yapan API",
    version="1.0"
)

from pathlib import Path

MODEL_PATH = Path(__file__).resolve().parent.parent / "model.pkl"
model = joblib.load(MODEL_PATH)


class MakineVerisi(BaseModel):
    air_temperature: float
    process_temperature: float
    rotational_speed: float
    torque: float
    tool_wear: float
    type_L: int
    type_M: int


@app.get("/")
def ana_sayfa():
    return {"mesaj": "Makine Arızası Tahmin API çalışıyor!"}


@app.post("/tahmin")
def tahmin(veri: MakineVerisi):
    giris = pd.DataFrame([{
        "Air temperature [K]": veri.air_temperature,
        "Process temperature [K]": veri.process_temperature,
        "Rotational speed [rpm]": veri.rotational_speed,
        "Torque [Nm]": veri.torque,
        "Tool wear [min]": veri.tool_wear,
        "Type_L": veri.type_L,
        "Type_M": veri.type_M
    }])

    sonuc = int(model.predict(giris)[0])

    return {
        "tahmin": sonuc,
        "durum": "Arıza riski var" if sonuc == 1 else "Normal"
    }
