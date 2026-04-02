# 🌾 AI-Based Crop & Fertilizer Recommendation System

## 🚀 Overview

This project is a **Smart Farming Assistant** built using Machine Learning and Streamlit.
It helps farmers and users to **predict the best crop and fertilizer** based on soil nutrients and environmental conditions.

The system also provides **guidance on how to grow the selected crop effectively**.

---

## 🎯 Features

* 🌱 Crop Recommendation using ML
* 🧪 Fertilizer Suggestion
* 📊 Model Confidence (Top 3 predictions)
* 🌿 Crop Growth Guidance (watering, care, duration, etc.)
* ⚡ Fast and user-friendly Streamlit interface

---

## 🧠 Technologies Used

* Python 🐍
* Streamlit 🌐
* Scikit-learn 🤖
* Pandas & NumPy 📊

---

## 📥 Input Parameters

* Nitrogen (N)
* Phosphorus (P)
* Potassium (K)
* Temperature 🌡️
* Humidity 💧
* Soil pH 🧪
* Rainfall 🌧️

---

## 📤 Output

* 🌱 Recommended Crop
* 🧪 Recommended Fertilizer
* 📋 Complete Grow Guide

---

## ⚙️ How It Works

1. User enters soil and environmental data
2. Machine Learning model processes the input
3. System predicts the best crop
4. Suitable fertilizer is recommended
5. Growth guidance is displayed

---

## 📁 Project Structure

```
.
├── app.py            # Main Streamlit app
├── model.py          # ML model logic
├── utils.py          # Helper functions
├── model.pkl         # Trained model file
├── requirements.txt  # Dependencies
└── .streamlit/
    └── config.toml   # Theme configuration
```

---

## ▶️ Run the Project

### Step 1: Install dependencies

```
pip install -r requirements.txt
```

### Step 2: Run the app

```
streamlit run app.py
```

---

## 🌍 Real-World Impact

* Helps farmers make better decisions
* Improves crop yield
* Reduces fertilizer misuse
* Supports smart agriculture

---

## 🚀 Future Enhancements

* Weather API integration 🌦️
* Mobile application 📱
* Real-time soil sensor integration
* Multi-language support 🌐

---

## 📌 Note

This system provides recommendations based on data.
For real farming decisions, consult agricultural experts.
