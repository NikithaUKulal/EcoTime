# EcoTime – Carbon Aware Scheduling System

EcoTime is an intelligent system that helps users perform digital activities at environmentally optimal times by analyzing carbon intensity. It combines Machine Learning and real-time data to promote sustainable computing practices.

---

## Features

- 🌿 Identifies **Green Time Windows**
- 🤖 Machine Learning-based carbon prediction
- 🌐 Real-time data using ElectricityMap API
- 🔄 Hybrid system (API + ML fallback)
- 🎨 Simple and user-friendly interface

---

## How It Works

1. Collects carbon intensity dataset  
2. Preprocesses and cleans data  
3. Trains ML model (Linear Regression)  
4. Fetches real-time carbon data using API  
5. Predicts and recommends optimal time windows  

---

## Tech Stack

### 🔹 Frontend
- React.js  
- CSS  

### 🔹 Backend
- Flask (Python)  

### 🔹 Machine Learning
- Scikit-learn  
- Pandas  
- NumPy  

### 🔹 API
- ElectricityMap API  

---

## Methodology

Data Collection → Data Preprocessing → Carbon Analysis → ML Prediction → Green Window Identification → Recommendation System → Feedback Loop  

---

## Setup Instructions

### 🔹 Backend Setup

```bash
pip install pandas numpy scikit-learn flask flask-cors requests
python train_model.py
python app.py
```
### 🔹 Frontend Setup
```bash
cd ecotime-frontend
npm install
npm start
```
## Future Enhancements
- Graph visualization of carbon trends
- Location-based recommendations
- Smart notifications
- Advanced ML models

## Project Goal
To reduce carbon emissions by helping users schedule tasks during low-carbon periods.
