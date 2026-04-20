# 🌍 Air Quality Prediction & Mapping System

## 📌 Overview
This project predicts Air Quality Index (AQI) using Machine Learning and visualizes pollution levels on an interactive map. It integrates **AI, geospatial analysis, and real-time data visualization** to provide meaningful insights into air quality conditions.

## 🚀 Key Features
- AQI Prediction using Machine Learning (Random Forest)
- Interactive Map with location-based AQI markers
- Heatmap visualization for pollution intensity
- AQI classification with color coding (Good → Hazardous)
- Time-series trend analysis of AQI
- Downloadable dataset and prediction reports
- Optional auto-location detection and auto-refresh

## 🛠 Tech Stack
- **Language:** Python  
- **Frontend:** Streamlit  
- **Machine Learning:** Scikit-learn (Random Forest)  
- **Data Processing:** Pandas, NumPy  
- **Visualization:** Folium, Streamlit  
- **API:** WAQI (World Air Quality Index)

## 📂 Project Structure

AQI/
├── app/
│ └── app.py # Streamlit application
│
├── src/
│ ├── data/
│ │ ├── fetch_data.py # Data collection
│ │ └── preprocess.py # Data preprocessing
│ │
│ ├── models/
│ │ └── train.py # Model training
│
├── data/
│ ├── raw/
│ └── processed/
│
├── models/
│ └── aq_model.pkl # Trained model
│
├── config/
│ └── config.yaml
│
├── requirements.txt
└── README.md

## ⚙️ Setup & Installation

### 1. Clone Repository
```bash
git clone https://github.com/Geethanya-Sri-Abirami/AQI.git
cd AQI

pip install -r requirements.txt

python -m streamlit run app/app.py
