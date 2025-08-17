# Healthcare Patient Data Analysis using PCA

## Project Overview

This project uses Principal Component Analysis (PCA) to analyze patient data, including Age, Blood Pressure, and Heart Rate. PCA helps reduce the dimensionality of the data while preserving the maximum variance, making it easier to visualize and identify patterns.

## Features

- Input Features: Age, Blood Pressure, Heart Rate

- Output: Principal Components (PC1, PC2)

**Analysis Goal:**

- Identify patterns and correlations between patient features.

- Reduce data dimensions for visualization and further analysis.

## Algorithm

- Principal Component Analysis (PCA) is used to:

- Find the directions (principal components) that capture the maximum variance in the dataset.

- Reduce dimensionality while retaining most of the data's information.

- Visualize patient data in a 2D plane using PC1 and PC2.

## How to Run

- Load your dataset into Python using pandas.

- Run the train_model.py to fit PCA and transform the data.

- Use app.py to input Age, Blood Pressure, and Heart Rate, and get PCA results.

- Visualize the data using PC1 vs PC2 plots.

## Usage

- Input patient data (Age, BP, Heart Rate) via the web interface.

- Get PC1 and PC2 values.

- Use the principal components to understand patterns in patient health.

## Project Folder
```
Healthcare_Patient_PCA/
│
├── dataset/
│   └── patient_data.csv       # CSV file containing Age, Blood Pressure, Heart Rate
│
├── templates/
│   └── index.html             # HTML file for web input
│
├── static/
│   └── style.css              # CSS file for styling
│
├── train_model.py             # Python script to train PCA model
├── app.py                     # Flask app to input data and display PCA results
├── requirements.txt           # Required Python libraries
└── README.md                  # Project description and instructions
```

## Output Interpretation

- PC1: Captures the maximum variance among patients. Higher PC1 values indicate patients deviating more from the average trend in features.

- PC2: Captures variance not explained by PC1, orthogonal to PC1.

- Visualization: Scatter plot of PC1 vs PC2 can help identify clusters or outliers in patient health data.

## Screenshots

![WhatsApp Image 2025-08-17 at 18 45 03](https://github.com/user-attachments/assets/60444ab6-fae3-4f19-8893-d57eaa5eae52)

![WhatsApp Image 2025-08-17 at 18 45 03 (1)](https://github.com/user-attachments/assets/e14860b7-b06f-402c-93ac-1502db703b6d)

