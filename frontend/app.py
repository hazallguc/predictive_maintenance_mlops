
import streamlit as st
import requests

API_URL = "http://api:8000"

st.set_page_config(
    page_title="Makine Arıza Tahmini",
    page_icon="\u2699\ufe0f",
    layout="centered"
)

st.title("\u2699\ufe0f Ak\u0131ll\u0131 Makine Ar\u0131za Tahmin Sistemi")
st.write("Makine sensör değerlerini girerek arıza tahmini yapabilirsiniz.")

try:
    health = requests.get(f"{API_URL}/health", timeout=3)
    if health.status_code == 200:
        st.success("API bağlantısı aktif.")
    else:
        st.warning("API sağlık kontrolü başarısız.")
except requests.RequestException:
    st.error("API bağlantısı kurulamadı.")

st.divider()
st.subheader("Makine Sensör Bilgileri")

col1, col2 = st.columns(2)

with col1:
    air_temperature = st.number_input("Hava sıcaklığı (K)", value=298.1)
    rotational_speed = st.number_input("Dönme hızı (rpm)", min_value=1, value=1551)
    tool_wear = st.number_input("Takım aşınması (dk)", min_value=0, value=120)

with col2:
    process_temperature = st.number_input("İşlem sıcaklığı (K)", value=308.6)
    torque = st.number_input("Tork (Nm)", min_value=0.0, value=42.8)
    machine_type = st.selectbox("Makine tipi", ["H", "L", "M"])

type_L = 1 if machine_type == "L" else 0
type_M = 1 if machine_type == "M" else 0

st.divider()

if st.button("Arıza Tahmini Yap", use_container_width=True):
    veri = {
        "air_temperature": air_temperature,
        "process_temperature": process_temperature,
        "rotational_speed": rotational_speed,
        "torque": torque,
        "tool_wear": tool_wear,
        "type_L": type_L,
        "type_M": type_M
    }

    try:
        response = requests.post(
            f"{API_URL}/predict",
            json=veri,
            timeout=10
        )

        if response.status_code == 200:
            sonuc = response.json()

            st.subheader("Makine Arıza Tahmin Sonucu")

            if sonuc["tahmin"] == 1:
                st.error("âš ï¸ ArÄ±za riski var!")
            else:
                st.success("✅ Makine normal çalışıyor.")

            col1, col2 = st.columns(2)

            with col1:
                st.metric("Arıza Olasılığı", f"%{sonuc['ariza_olasiligi']}")
                st.progress(sonuc["ariza_olasiligi"] / 100)

            with col2:
                st.metric("Normal Olasılığı", f"%{sonuc['normal_olasiligi']}")
                st.progress(sonuc["normal_olasiligi"] / 100)

            st.write("Model tahmini:", sonuc["tahmin"])
            st.write("Durum:", sonuc["durum"])

        else:
            st.error(f"Tahmin başarısız: {response.text}")

    except requests.RequestException as hata:
        st.error(f"API bağlantı hatası: {hata}")


