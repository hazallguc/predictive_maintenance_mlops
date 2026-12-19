
import os
import math

from fastapi import FastAPI
from pydantic import BaseModel, Field
import mlflow
import mlflow.sklearn
import pandas as pd


app = FastAPI(
    title="Makine Arızası Tahmin API",
    description="MLflow Registry üzerinden champion model ile tahmin",
    version="3.2"
)


# MLflow bağlantısı
mlflow.set_tracking_uri(
    os.getenv(
        "MLFLOW_TRACKING_URI",
        "sqlite:///C:/Projects/predictive_maintenance_mlops/notebooks/mlflow.db"
    )
)


# Champion model
MODEL_URI = "models:/PredictiveMaintenance_RandomForest@champion"
model = mlflow.sklearn.load_model(MODEL_URI)


class MakineVerisi(BaseModel):
    air_temperature: float
    process_temperature: float
    rotational_speed: float = Field(gt=0)
    torque: float
    tool_wear: float
    type_L: int = Field(ge=0, le=1)
    type_M: int = Field(ge=0, le=1)


@app.get("/")
def ana_sayfa():
    return {
        "mesaj": "Makine Arızası Tahmin API çalışıyor!",
        "model": MODEL_URI,
        "ozellik_sayisi": 10
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "model": MODEL_URI,
        "model_loaded": model is not None
    }


def tahmin_olustur(veri: MakineVerisi):

    temperature_difference = (
        veri.process_temperature - veri.air_temperature
    )

    torque_per_rpm = veri.torque / veri.rotational_speed

    power = (
        veri.torque * 2 * math.pi * veri.rotational_speed / 60
    )

    giris = pd.DataFrame([{
        "Air temperature [K]": veri.air_temperature,
        "Process temperature [K]": veri.process_temperature,
        "Rotational speed [rpm]": veri.rotational_speed,
        "Torque [Nm]": veri.torque,
        "Tool wear [min]": veri.tool_wear,
        "Temperature Difference [K]": temperature_difference,
        "Torque per RPM": torque_per_rpm,
        "Power [W]": power,
        "Type_L": veri.type_L,
        "Type_M": veri.type_M
    }])

    sonuc = int(model.predict(giris)[0])

    olasiliklar = model.predict_proba(giris)[0]
    siniflar = list(model.classes_)

    ariza_olasiligi = float(
        olasiliklar[siniflar.index(1)]
    ) * 100

    normal_olasiligi = float(
        olasiliklar[siniflar.index(0)]
    ) * 100

    return {
        "tahmin": sonuc,
        "durum": "Arıza riski var" if sonuc == 1 else "Normal",
        "ariza_olasiligi": round(ariza_olasiligi, 2),
        "normal_olasiligi": round(normal_olasiligi, 2)
    }


@app.post("/predict")
def predict(veri: MakineVerisi):
    return tahmin_olustur(veri)


# Eski endpoint korunuyor
@app.post("/tahmin")
def tahmin(veri: MakineVerisi):
    return tahmin_olustur(veri)

