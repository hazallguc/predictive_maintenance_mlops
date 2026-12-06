
from fastapi import FastAPI
from pydantic import BaseModel, Field
import mlflow
import mlflow.sklearn
import pandas as pd
import math

app = FastAPI(
    title="Makine Arızası Tahmin API",
    description="MLflow üzerinden kayıtlı modelle makine arızası tahmini",
    version="3.0"
)

# MLflow bağlantısı
mlflow.set_tracking_uri(
    "sqlite:///C:/Projects/predictive-maintenance-mlops/notebooks/mlflow.db"
)

# Registry'deki champion modelini yükle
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


@app.post("/tahmin")
def tahmin(veri: MakineVerisi):

    # Feature Engineering
    temperature_difference = (
        veri.process_temperature - veri.air_temperature
    )

    torque_per_rpm = veri.torque / veri.rotational_speed

    power = (
        veri.torque * 2 * math.pi * veri.rotational_speed / 60
    )

    # Eğitimde kullanılan 10 özellik ve aynı sıralama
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

    return {
        "tahmin": sonuc,
        "durum": "Arıza riski var" if sonuc == 1 else "Normal"
    }
