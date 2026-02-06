# ❤️ Heart Attack Prediction System

## 📌 Project Overview

This project focuses on building a **Heart Attack Prediction System** using machine learning. The goal is to analyze patient health data and predict the **risk of heart attack** based on multiple medical features. This system can help in **early detection**, **risk assessment**, and **decision support**.

The model is trained on structured clinical data and uses classification algorithms to predict whether a person is **at risk (1)** or **not at risk (0)** of a heart attack.

---

## 🎯 Objectives

* Predict heart attack risk using patient health features
* Understand which medical features are most important
* Visualize and evaluate model performance
* Help learners understand ML in healthcare step by step

---

## 📊 Dataset Description

Each row represents one patient, and each column represents a medical feature.

### 🔑 Target Variable

* **num** → Heart attack risk

  * `0` = No heart disease
  * `1` = Heart disease present

---

## 🧬 Feature Explanation (All Columns)

### 1. **age**

* Age of the patient (in years)
* Higher age generally increases heart attack risk

### 2. **sex**

* Gender of the patient

  * `0` = Female
  * `1` = Male

### 3. **cp (Chest Pain Type)**

* Type of chest pain experienced

  * `0` = Typical angina
  * `1` = Atypical angina
  * `2` = Non-anginal pain
  * `3` = Asymptomatic

### 4. **trestbps (Resting Blood Pressure)**

* Blood pressure at rest (mm Hg)
* High BP increases heart disease risk

### 5. **chol (Serum Cholesterol)**

* Cholesterol level in mg/dl
* High cholesterol can block arteries

### 6. **fbs (Fasting Blood Sugar)**

* Fasting blood sugar level

  * `1` = > 120 mg/dl (high)
  * `0` = Normal

### 7. **restecg (Resting ECG Results)**

* Electrocardiographic results at rest

  * `0` = Normal
  * `1` = ST-T wave abnormality
  * `2` = Left ventricular hypertrophy

### 8. **thalach (Maximum Heart Rate Achieved)**

* Higher values usually indicate better heart function

### 9. **exang (Exercise Induced Angina)**

* Chest pain during exercise

  * `1` = Yes
  * `0` = No

### 10. **oldpeak (ST Depression)**

* ST depression induced by exercise
* **Very important feature**
* Higher value = higher heart risk

### 11. **slope (Slope of Peak Exercise ST Segment)**

* `0` = Upsloping
* `1` = Flat
* `2` = Downsloping

### 12. **ca (Number of Major Vessels)**

* Number of vessels colored by fluoroscopy (0–4)
* More vessels → higher risk

### 13. **thal**

* Thalassemia condition

  * `1` = Normal
  * `2` = Fixed defect
  * `3` = Reversible defect

---

## ⭐ Important Features

Based on feature importance and analysis:

* **oldpeak** (most dominant)
* **cp (chest pain)**
* **thalach**
* **ca**
* **exang**

These features strongly influence heart attack prediction.

---

## 🤖 Machine Learning Models Used

* Logistic Regression
* Random Forest Classifier
* XGBoost (optional)

Random Forest performed best due to:

* High accuracy
* Feature importance support
* Robustness to noise

---

## 📈 Model Evaluation Metrics

* Accuracy
* Precision
* Recall
* F1-score
* Confusion Matrix

Example:

```
Accuracy: 83%
Precision: 0.85
Recall: 0.89
```

---

## 📊 Visualization

* Feature importance bar chart
* Confusion matrix heatmap
* Distribution plots for key features

---

## 🛠️ Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Matplotlib / Seaborn

---

## 🚀 How to Run the Project

1. Clone the repository
2. Install required libraries
3. Load the dataset
4. Train the model
5. Evaluate results

---

## ⚠️ Disclaimer

This project is for **educational purposes only** and should **not** be used as a medical diagnosis tool.

---

## 🙌 Conclusion

This Heart Attack Prediction system demonstrates how machine learning can help analyze medical data and identify high-risk patients. Features like **oldpeak**, **chest pain**, and **heart rate** play a crucial role in prediction.

---

## 👤 Author

**Mahesh Kumar Sahu**

Machine Learning Enthusiast 💻❤️
