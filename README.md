# Hotel Booking Analysis & Cancellation Prediction

A data analysis and machine learning project that explores hotel booking patterns, customer behavior, revenue performance, and booking cancellations using Python.

## Project Overview

This project analyzes hotel booking data to identify important trends and patterns in customer reservations.

It focuses on understanding booking cancellations, comparing City Hotels and Resort Hotels, exploring customer preferences, analyzing room pricing, and predicting whether a booking is likely to be cancelled using machine learning.

The project combines Exploratory Data Analysis (EDA) with predictive modelling to generate meaningful business insights that can help hotels improve booking strategies and decision-making.

## Project Objectives

### Data Analysis
- Analyze hotel booking patterns.
- Understand booking cancellation behavior.
- Compare City Hotels and Resort Hotels.
- Explore Average Daily Rate (ADR) trends.
- Analyze customer types and market segments.
- Estimate revenue from completed stays.
- Identify important business insights.

### Machine Learning
- Develop a machine learning model to predict booking cancellations.
- Prepare features for machine learning.
- Train and evaluate multiple classification algorithms.
- Compare model performance.
- Select and save the best-performing model.

## Tools and Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Jupyter Notebook
- VS Code
- Joblib
- Git and GitHub

## Project Structure

```text
hotel-intelligence/
│
├── data/
│   ├── raw/
│   │   └── hotel_bookings.csv
│   │
│   └── cleaned/
│       └── hotel_bookings_clean.csv
│
├── notebooks/
│   ├── hotel_booking_analysis.ipynb
│   └── hotel_cancellation_prediction.ipynb
│
├── models/
│   └── hotel_cancellation_model.pkl
│
├── visualization/
│
├── src/
│
└── README.md
```

## Dataset

The project uses a hotel booking dataset containing reservation details for City Hotels and Resort Hotels.

The cleaned dataset contains:

- 87,378 booking records
- 35 columns

The dataset includes information about booking dates, customer types, room types, market segments, pricing, and cancellation status.

## Data Analysis

Exploratory Data Analysis was performed to understand booking patterns and customer behavior.

### Key Findings

- Overall cancellation rate was approximately 27.48%.
- City Hotels had a higher cancellation rate than Resort Hotels.
- August recorded the highest monthly cancellation rate.
- Longer booking lead times were associated with higher cancellation rates.
- Online Travel Agents contributed the highest booking volume.
- Transient customers had the highest Average Daily Rate (ADR).

### Business Insights

The analysis suggests that hotels can benefit from monitoring bookings with longer lead times, understanding cancellation patterns across customer segments, and improving booking strategies to reduce revenue uncertainty.

## Machine Learning – Cancellation Prediction

A classification model was developed to predict whether a hotel booking would be cancelled.

### Target Variable

`is_canceled`

- 0 – Booking Not Cancelled
- 1 – Booking Cancelled

### Machine Learning Workflow

1. Loaded the cleaned dataset.
2. Selected relevant features and target variable.
3. Identified categorical and numerical features.
4. Applied missing-value imputation.
5. Used One-Hot Encoding for categorical features.
6. Applied Standard Scaling to numerical features.
7. Split the dataset into training and testing sets (80:20).
8. Trained three classification algorithms.
9. Evaluated and compared model performance.
10. Saved the best-performing model using Joblib.

### Models Trained

1. Logistic Regression
2. Decision Tree Classifier
3. Random Forest Classifier

### Model Performance Comparison

| Model | Accuracy | Cancellation Precision | Cancellation Recall | Cancellation F1-score |
|---|---:|---:|---:|---:|
| Logistic Regression | 74.49% | 52% | 77% | 62% |
| Decision Tree | 74.59% | 52% | 86% | 65% |
| Random Forest | 75.72% | 54% | 84% | 66% |

### Best Performing Model: Random Forest

Random Forest achieved the highest overall accuracy among the three tested models.

**Performance:**
- Accuracy: 75.72%
- Cancellation Precision: 54%
- Cancellation Recall: 84%
- Cancellation F1-score: 66%

The model correctly identified 4,031 out of 4,802 actual cancelled bookings in the test dataset.

### Model Saving

The trained Random Forest model was saved using Joblib.

```text
models/hotel_cancellation_model.pkl
```

This allows the model to be loaded and reused for future predictions without retraining.

## How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/anjalibisht0600/hotel-booking-analysis.git
```

### 2. Navigate to the Project Folder

```bash
cd hotel-booking-analysis
```

### 3. Install Required Libraries

```bash
pip install pandas numpy matplotlib seaborn scikit-learn jupyter joblib
```

### 4. Open Jupyter Notebook

```bash
jupyter notebook
```

### 5. Run the Notebooks

Run the notebooks in the following order:

1. `hotel_booking_analysis.ipynb`
2. `hotel_cancellation_prediction.ipynb`

**Note:** The cleaned dataset is generated by the analysis notebook and used by the machine learning notebook.

## Conclusion

This project combines data analysis and machine learning to explore hotel booking behavior and predict potential booking cancellations.

The analysis provides insights into customer preferences, cancellation trends, and revenue performance.

Among the three machine learning algorithms tested, Random Forest achieved the best overall performance with 75.72% accuracy and 84% recall for cancelled bookings.

The project demonstrates how data analysis and machine learning can support better decision-making in the hospitality industry.

---

**Author:** Anjali Bisht

**Project Type:** Data Analysis & Machine Learning

**Domain:** Hospitality Analytics