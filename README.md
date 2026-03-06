CarML – Predictive Maintenance for Vehicles
 
A white‑box machine learning system that forecasts repair dates and helps minimise vehicle downtime.
 
![Python 3.8](https://img.shields.io/badge/Python-3.8+-blue?logo=python)
![SciKit](https://img.shields.io/badge/scikit--learn-latest-orange)
![MIT License](https://img.shields.io/badge/License-MIT-yellow.svg)
 
---
 
📌 Overview
 
CarML is an intelligent system designed to predict future repairs for individual vehicles based on historical telematic data and current condition indicators. The project’s core goal is to minimise vehicle downtime by enabling proactive maintenance scheduling. Unlike black‑box approaches, CarML uses white‑box machine learning (decision trees / random forests), so every prediction comes with an explanation – users can see exactly which factors influenced the forecast (e.g., “brake pads need replacement in 3 months due to high braking intensity and mileage”).
 
The system covers the full analytics pipeline: data ingestion, cleaning, feature engineering, model training (with hyperparameter optimisation), and visualisation through an interactive dashboard. Moreover, CarML is designed to integrate seamlessly with my REA framework, turning raw predictions into actionable calendar events.
 
---
 
✨ Key Features
 
· Predictive modelling – forecasts repair dates and types (e.g., “oil change”, “brake pad replacement”).
· White‑box transparency – uses interpretable models so that maintenance staff can trust and verify the recommendations.
· Full data pipeline – from raw telematics (mileage, error codes, driving behaviour) to cleaned, feature‑rich datasets.
· Hyperparameter optimisation – employs Optuna to automatically tune model parameters for best performance.
· Interactive dashboard – built with Streamlit (or similar) to visualise fleet health, highlight at‑risk vehicles, and support management decisions.
· REA integration – outputs predictions in a format that can be consumed by REA Extensions, feeding directly into a maintenance schedule.
 
---
 
🛠️ Technologies Used
 
· Python 3.8+ – primary language.
· pandas, numpy – data manipulation and analysis.
· scikit‑learn – machine learning models (RandomForestRegressor/Classifier, decision trees).
· Optuna – hyperparameter optimisation.
· Streamlit – interactive dashboard for visualisation.
· Jupyter Notebook – exploratory data analysis and prototyping.
· Git – version control.
 
---
 
📊 Data Pipeline & Methodology
 
1. Data Acquisition
   · Simulated or real telematics data (mileage, engine hours, fault codes, driving style metrics, environmental conditions).
   · Historical repair records (dates, types, costs).
2. Preprocessing & Cleaning
   · Handle missing values, outliers.
   · Normalise/standardise numerical features.
   · Convert categorical data (e.g., error codes) using tokenisation or one‑hot encoding.
3. Feature Engineering
   · Create derived features: average trip length, braking intensity index, engine load patterns, time since last repair, etc.
   · Incorporate domain knowledge about wear‑and‑tear.
4. Model Training
   · Split data into train/validation/test sets.
   · Train multiple models (decision trees, random forests) with white‑box interpretability.
   · Use Optuna to optimise hyperparameters (max depth, number of estimators, etc.).
   · Evaluate performance (MAE, RMSE for regression; accuracy, F1 for classification).
5. Prediction & Explanation
   · For each vehicle, the model outputs estimated repair dates and descriptions.
   · Feature importance and decision paths are visualised to explain why a repair is predicted.
6. Dashboard & Integration
   · Streamlit dashboard shows fleet overview, predicted repairs, and risk alerts.
   · Predictions are exported as JSON/CSV and can be fed into REA via a custom Extension.
 
---
 
🧠 What I Learned & Achieved
 
· End‑to‑end ML workflow – from raw data to deployable predictions.
· Interpretable AI – understanding and implementing white‑box models is crucial for real‑world acceptance.
· Optimisation techniques – hyperparameter tuning significantly improved model accuracy.
· Integration skills – bridging an ML system with a scheduling framework (REA) taught me how to build modular, composable software.
· Domain knowledge – learning about vehicle telematics and maintenance cycles gave me insight into practical engineering problems.
 
---
 
🔗 Integration with REA
 
One of the most powerful aspects of CarML is its ability to plug into the REA ecosystem:
 
· A dedicated Extension reads CarML’s predictions.
· A custom App converts these predictions into EventTable entries (with start/stop times).
· A Render displays the resulting maintenance calendar alongside other planned events.
 
This integration turns abstract AI forecasts into concrete, actionable schedules – exactly the kind of smart tool that can help fleet operators reduce downtime and save costs.
 
---
```
📂 Repository Structure
 
CarML/
├── data/               # Sample data (or links to data sources)
├── notebooks/          # Jupyter notebooks for EDA and prototyping
├── src/
│   ├── preprocessing/  # Data cleaning and feature engineering
│   ├── models/         # Model definitions and training scripts
│   ├── optimisation/   # Optuna hyperparameter optimisation
│   └── dashboard/      # Streamlit dashboard code
├── tests/              # Unit tests (if any)
├── README.md           # This file
├── requirements.txt    # Python dependencies
└── config.yaml         # Configuration for data paths, model params
```
---
 
📄 License
 
This project is open source under the MIT License – feel free to use, adapt, and contribute.
 
---
 
🙋‍♂️ About the Author
 
CarML was created by Vladislav Sheremet, a first‑year Electrical Engineering and Information Technology student at Hochschule München. It grew from my interest in combining machine learning with practical engineering challenges. The project is actively developed and is part of my portfolio for the TUM Asia application.
