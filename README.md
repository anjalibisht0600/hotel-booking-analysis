# Hotel Booking Analysis

A data analysis project exploring hotel booking patterns, cancellations, customer behavior, and revenue performance using Python.

## Project Overview

This project analyzes hotel booking data to identify important trends and patterns in customer reservations. It focuses on understanding booking cancellations, comparing City Hotels and Resort Hotels, exploring customer preferences, and analyzing room pricing.

The goal is to generate meaningful business insights that can help hotels improve booking strategies and decision-making.

## Objectives

- Analyze hotel booking patterns.
- Understand booking cancellation behavior.
- Compare City Hotels and Resort Hotels.
- Explore Average Daily Rate (ADR) trends.
- Analyze customer types and market segments.
- Estimate revenue from completed stays.
- Generate actionable business insights.

## Tools and Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Jupyter Notebook
- VS Code

## Project Structure

```text
Hotel-Project/
│
├── data/
│   ├── raw/
│   │   └── hotel_bookings.csv
│   └── cleaned/
│       └── hotel_bookings_clean.csv
│
├── notebooks/
│   └── hotel_booking_analysis.ipynb
│
├── src/
├── visualization/
└── README.md
```

## Data Cleaning

The dataset was cleaned and prepared for analysis through:

- Handling missing values.
- Removing duplicate records.
- Checking invalid numerical values.
- Examining unrealistic guest counts and room prices.
- Performing data quality validation.

**Final cleaned dataset:**
- Rows: 87,378
- Columns: 35

## Key Findings

- Overall booking cancellation rate was approximately 27.5%.
- City Hotels had a higher cancellation rate than Resort Hotels.
- August recorded the highest monthly cancellation rate at approximately 32.18%.
- Longer booking lead times were associated with higher cancellation rates.
- Online Travel Agencies (Online TA) generated the highest booking volume.
- Transient customers had the highest average ADR.
- City Hotels generated higher estimated revenue from completed stays.

## Analysis Performed

1. Dataset exploration
2. Data cleaning and preprocessing
3. Exploratory Data Analysis (EDA)
4. Booking cancellation analysis
5. Lead time analysis
6. Customer behavior analysis
7. Market segment analysis
8. ADR analysis
9. Revenue analysis
10. Final business insights

## How to Run

Clone this repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate to the project folder:

```bash
cd Hotel-Project
```

Install the required libraries:

```bash
pip install pandas numpy matplotlib seaborn jupyter
```

Start Jupyter Notebook:

```bash
jupyter notebook
```

Open `notebooks/hotel_booking_analysis.ipynb` and run all cells.

## Conclusion

This project demonstrates Python-based data analysis to understand hotel booking behavior, identify cancellation patterns, explore pricing trends, and generate meaningful business insights.

It provides a foundation for further work in hotel demand forecasting and booking cancellation prediction.

## Author

Created as a data analytics portfolio project.