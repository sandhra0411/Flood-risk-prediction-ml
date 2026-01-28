# Flood Risk Prediction using Multi-Year Rainfall and Weather Data

## 📌 Project Overview
This project focuses on predicting **flood risk levels** using multi-year rainfall and weather-related data.  
Instead of binary flood prediction, the model classifies flood risk into **four levels**, making it more informative for disaster preparedness and planning.

## 🎯 Objective
To predict flood risk levels based on rainfall patterns, weather conditions, seasonal factors, and regional subdivisions.

### Flood Risk Levels:
- 0 → No Risk
- 1 → Low Risk
- 2 → Moderate Risk
- 3 → High Risk

## 📊 Dataset Description
The dataset contains more than **6000 records** with the following features:

### Input Features:
- Subdivision / Region
- Year
- Month
- Season
- Rainfall (mm)
- Rainfall Intensity
- Humidity
- Temperature
- Wind Speed
- Terrain Type

### Output Feature:
- Flood Risk Level (Multi-class)

## 🛠️ Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib / Seaborn
- Streamlit (for UI)

## ⚙️ Methodology
1. Data preprocessing and cleaning
2. Feature encoding and scaling
3. Train-test split
4. Machine learning model training
5. Model performance evaluation
6. Streamlit-based user interface for prediction

## 📈 Model Evaluation
The model is evaluated using:
- Accuracy
- Precision
- Recall
- F1-score
- Confusion Matrix

## 💻 Streamlit Application
The Streamlit UI allows users to:
- Select subdivision and season
- Adjust rainfall and weather parameters
- Predict flood risk level interactively
- Visualize results using charts and maps

## 📁 Project Structure
Flood_Risk_Prediction/
│── dataset/
│ └── flood_data.csv
│── notebooks/
│ └── model_training.ipynb
│── app.py
│── README.md