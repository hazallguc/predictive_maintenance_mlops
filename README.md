# ⚙️ Predictive Maintenance – Makine Arızası Tahmin Sistemi

Bu proje, Python programlama dili ve makine öğrenmesi yöntemleri kullanılarak endüstriyel makinelerde meydana gelebilecek arızaları önceden tahmin etmek amacıyla geliştirilmiş uçtan uca bir MLOps uygulamasıdır.

AI4I 2020 Predictive Maintenance veri seti kullanılarak makine öğrenmesi modeli eğitilmiş, model performansı değerlendirilmiş ve MLflow Model Registry ile yönetilmiştir. FastAPI aracılığıyla tahmin servisi oluşturulmuş, Streamlit ile kullanıcı dostu bir arayüz geliştirilmiş ve Docker Compose kullanılarak uygulamanın servisleri konteyner ortamında çalıştırılmıştır.

---

## 🎬 Proje Tanıtımı

Projenin amacı; makine sensörlerinden elde edilen verileri analiz ederek olası arızaları önceden tespit etmek, bakım süreçlerini desteklemek ve plansız makine duruşlarının azaltılmasına katkı sağlamaktır.

---

## 🛠️ Teknik Özellikler

- **Programlama Dili:** Python 3.11
- **Makine Öğrenmesi:** Scikit-learn
- **Veri Analizi:** Pandas, NumPy
- **Veri Görselleştirme:** Matplotlib
- **Model Takibi ve Yönetimi:** MLflow
- **Veri Versiyonlama:** DVC
- **API:** FastAPI
- **API Sunucusu:** Uvicorn
- **Kullanıcı Arayüzü:** Streamlit
- **Konteyner Teknolojisi:** Docker
- **Servis Yönetimi:** Docker Compose
- **Versiyon Kontrolü:** Git ve GitHub
- **Veri Seti:** AI4I 2020 Predictive Maintenance Dataset

---

## ✨ Proje Özellikleri

- **Veri Analizi:** Makine sensör verilerinin incelenmesi ve keşifsel veri analizi (EDA).
- **Veri Görselleştirme:** Sensör dağılımları, korelasyon grafikleri, arıza türleri ve hedef değişken analizleri.
- **Özellik Mühendisliği:** Sıcaklık farkı, tork/devir oranı ve güç gibi yeni özelliklerin oluşturulması.
- **Makine Öğrenmesi:** Random Forest algoritması kullanılarak makine arızası tahmin modeli geliştirilmesi.
- **Model Optimizasyonu:** Grid Search ve çapraz doğrulama ile model performansının iyileştirilmesi.
- **Model Değerlendirme:** Accuracy, Precision, Recall, F1-score ve Balanced Accuracy metriklerinin incelenmesi.
- **MLflow Entegrasyonu:** Deneylerin, parametrelerin ve model performanslarının takip edilmesi.
- **Model Registry:** Eğitilen modellerin kayıt altına alınması ve Champion alias üzerinden yönetilmesi.
- **DVC Entegrasyonu:** Veri setinin ve veri sürümlerinin takip edilmesi.
- **FastAPI Servisi:** Makine sensör değerleri üzerinden tahmin alınabilmesi için REST API oluşturulması.
- **Streamlit Arayüzü:** Kullanıcıların makine verilerini girerek arıza tahmini alabilmesi.
- **Docker Entegrasyonu:** MLflow, API ve Streamlit servislerinin Docker Compose ile birlikte çalıştırılması.
- **Git ve GitHub:** Proje dosyalarının ve geliştirme geçmişinin versiyon kontrolüyle yönetilmesi.

---

## 📊 Model Performansı

Projenin son aşamasında optimize edilen Random Forest modeli kullanılmıştır.

| Performans Metriği | Sonuç |
|---|---:|
| Accuracy | 0.989 |
| Balanced Accuracy | 0.895 |
| Precision | 0.871 |
| Recall | 0.794 |
| F1-Score | 0.831 |
| Cross Validation F1 | 0.817 |

Model, dengesiz veri setinde arıza sınıfını daha iyi öğrenebilmesi için `class_weight="balanced"` parametresiyle eğitilmiştir.

---

## 📂 Proje Yapısı ve Modüller

```text
predictive_maintenance_mlops/
│
├── api/
│   ├── Dockerfile
│   └── requirements.txt
│
├── data/
│   ├── ai4i2020.csv.dvc
│   └── .gitignore
│
├── frontend/
│   ├── app.py
│   ├── Dockerfile
│   └── requirements.txt
│
├── mlflow_server/
│   └── Dockerfile
│
├── notebooks/
│   ├── veri_inceleme.ipynb
│   ├── confusion_matrix_optimized.png
│   ├── grid_search_results.csv
│   └── grid_search_results_10_features.csv
│
├── reports/
│   └── figures/
│       ├── 01_hedef_dagilimi.png
│       ├── 02_urun_tipine_gore_ariza.png
│       ├── 03_sensor_dagilimlari.png
│       ├── 04_ariza_sensor_karsilastirmasi.png
│       ├── 05_sensor_korelasyonu.png
│       ├── 06_tork_donus_hizi.png
│       └── 07_ariza_turleri.png
│
├── src/
│   └── app.py
│
├── .dvc/
├── .vscode/
├── .dockerignore
├── .dvcignore
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── model.pkl
├── requirements.txt
└── README.md
```

### 1. Veri Analizi ve Ön İşleme

`notebooks/veri_inceleme.ipynb` dosyasında veri seti incelenmiş, sensör değerleri analiz edilmiş, görselleştirmeler oluşturulmuş ve model geliştirme sürecine yönelik çalışmalar gerçekleştirilmiştir.

### 2. Özellik Mühendisliği ve Model Eğitimi

Makine sensörlerinden elde edilen sıcaklık, tork, dönüş hızı ve takım aşınması gibi değişkenler kullanılmıştır. Model performansını artırmak amacıyla yeni özellikler oluşturulmuş ve Random Forest algoritması optimize edilmiştir.

### 3. MLflow ve Model Registry

MLflow kullanılarak model deneyleri, parametreler ve performans metrikleri kayıt altına alınmıştır. Eğitilen modeller Model Registry üzerinde yönetilmiş ve son model Champion alias ile belirlenmiştir.

### 4. DVC ile Veri Versiyonlama

DVC kullanılarak veri setinin sürüm takibi gerçekleştirilmiştir. Git ile DVC dosyaları, DVC ile ise veri dosyasının sürüm bilgileri yönetilmiştir.

### 5. FastAPI Tahmin Servisi

`src/app.py` dosyasında FastAPI tabanlı tahmin servisi geliştirilmiştir. Servis, MLflow Model Registry üzerinden Champion modelini yükleyerek gelen sensör değerleri için tahmin üretmektedir.

Başlıca API uç noktaları:

- `/` – API ana sayfası
- `/health` – Servis ve model sağlık kontrolü
- `/predict` – Makine arızası tahmini
- `/tahmin` – Türkçe tahmin uç noktası

### 6. Streamlit Kullanıcı Arayüzü

`frontend/app.py` dosyasında Streamlit kullanılarak kullanıcı arayüzü geliştirilmiştir. Kullanıcılar makine sensör değerlerini girerek API üzerinden arıza tahmini alabilmektedir.

### 7. Docker ve Docker Compose

Docker kullanılarak uygulama servisleri konteynerleştirilmiştir. Docker Compose ile MLflow, FastAPI ve Streamlit servislerinin birlikte çalışması sağlanmıştır.

---

## 🚀 Nasıl Çalıştırılır?

### 1. Projeyi bilgisayarınıza indirin

```bash
git clone https://github.com/hazallguc/predictive_maintenance_mlops.git
```

### 2. Proje klasörüne girin

```bash
cd predictive_maintenance_mlops
```

### 3. Python sanal ortamı oluşturun

```bash
python -m venv .venv
```

Windows PowerShell için:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Gerekli kütüphaneleri yükleyin

```bash
pip install -r requirements.txt
```

### 5. Docker servislerini başlatın

Docker Desktop'ın açık olduğundan emin olun.

```bash
docker compose up --build -d
```

### 6. Uygulamaya erişin

Servisler başlatıldıktan sonra aşağıdaki adreslerden erişilebilir:

| Servis | Adres |
|---|---|
| Streamlit Arayüzü | http://localhost:8501 |
| FastAPI | http://localhost:8000 |
| FastAPI Swagger | http://localhost:8000/docs |
| MLflow Arayüzü | http://localhost:5000 |

Servisleri durdurmak için:

```bash
docker compose down
```

---

## 📌 Kullanılan Veri Seti

Projede, UCI Machine Learning Repository tarafından yayımlanan **AI4I 2020 Predictive Maintenance Dataset** kullanılmıştır.

Veri seti; makine çalışma koşullarını temsil eden sensör değerleri ve makine arızası bilgilerini içermektedir.

Veri setinde 10.000 gözlem ve 14 sütun bulunmaktadır.

---

## 🔗 GitHub Repository

Projenin kaynak kodlarına, geliştirme geçmişine ve sürüm kayıtlarına aşağıdaki bağlantıdan ulaşabilirsiniz:

[Predictive Maintenance MLOps – GitHub](https://github.com/hazallguc/predictive_maintenance_mlops)

---

*Bu proje, Yapay Zeka Operatörlüğü eğitimi kapsamında makine öğrenmesi, veri analizi, model yönetimi, API geliştirme ve MLOps süreçlerini uygulamalı olarak öğrenmek amacıyla akademik çalışma olarak hazırlanmıştır.*
