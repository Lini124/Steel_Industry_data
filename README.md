<h1 align="center">🏭Prediction of Energy Consumption in the Steel Industry Using Machine Learning</h1>

- **Name:** Lini P M
- **Organization:** Entri Elevate
- **Date** : 19-12-2026

 <h3> 📂1. Project Overview </h3>

Energy consumption is an important factor in the steel industry. Predicting electricity usage helps industries understand their energy requirements, improve efficiency, and reduce operational costs.

This project uses machine learning techniques to predict electricity consumption in the steel industry based on electrical parameters and operational information.

 <h3>🚩2. Project Objectives</h3>
The main objectives of this project are:

1. To analyze the energy consumption patterns in the steel industry.
2. To identify the important factors affecting electricity consumption.
3. To perform data cleaning and preprocessing.
4. To explore the dataset using Exploratory Data Analysis (EDA).
5. To visualize the relationship between different features and energy consumption.
6. To build machine learning regression models to predict electricity consumption.
7. To compare the performance of different machine learning algorithms.
8. To identify the best-performing model using evaluation metrics.
9. To understand how machine learning can help improve energy management and efficiency in steel industries.

 <h3>⚒️3. Technologies Used </h3>
 
- Python
- Jupyter Notebook
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib
- Screamlit

<h3>🤖4. Machine Learning Model </h3>

**Algorithms:**
- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor
- Gradient Boosting Regressor

**Problem Type:** Supervised Learning – Regression

**Target Variable:** `Usage_kWh`

The machine learning models are trained to predict electricity consumption in the steel industry based on the available electrical and operational features. Different regression algorithms are compared to identify the best-performing model. The selected model is saved using Joblib and deployed through a Streamlit web application.

 <h3>📂4. Project Structure </h3>

```text
Steel-Industry-Energy-Consumption/
│
├── README.md
├── requirements.txt
├── app.py
├── model.pkl
│
├── dataset/
│   └── Steel_industry_data.csv
│
├── notebooks/
│   └── Steel_Industry_Energy_Consumption.ipynb
│
└── screenshots/
    └── application_screenshot.png
```

 <h3>💾5. Dataset </h3>

**Dataset Name**: Steel Industry Energy Consumption Dataset

**Dataset File**: Steel_industry_data.csv

**Dataset Source**: UCI Machine Learning Repository

**Dataset Description:**

The dataset contains information about electricity consumption in the steel industry, including electrical parameters, operational details, and time-related information. It is used to analyze energy consumption patterns and predict electricity usage.

**Dataset Features:**

The dataset contains the following input features:


- date : Date of energy consumption

- Usage_kWh : Electricity consumption in kilowatt-hours

- Lagging_Current_Reactive_Power_kVarh : Lagging current reactive power

- Leading_Current_Reactive_Power_kVarh : Leading current reactive power

- CO2(tCO2) : Carbon dioxide emissions

- Lagging_Current_Power_Factor : Lagging current power factor

- Leading_Current_Power_Factor : Leading current power factor

- NSM : Number of seconds from midnight

- WeekStatus : Indicates weekday or weekend

- Day_of_week : Day of the week

- Load_Type : Type of electrical load

- Target Variable : Target Column: Usage_kWh

The target variable represents electricity consumption in kilowatt-hours. The machine learning models use the available input features to predict electricity consumption.

**Dataset File**

The original dataset is available in the dataset folder:

dataset/Steel_industry_data.csv

This dataset is used for data preprocessing, exploratory data analysis, model training, and evaluation.

<h3>🚀6. Streamlit Deployment</h3>

An interactive Streamlit application is developed to:

- Accept electrical and operational parameters through user inputs.
- Process the input data.
- Load the trained machine learning model using Joblib.
- Generate electricity consumption predictions.
- Display the predicted energy consumption in kWh.

<h3>💻7. How to Run the Project</h3>

**Step 1: Clone the repository**

```bash
https://github.com/Lini124/Steel_Industry_data.git
```

**Step 2: Navigate to the project directory**

```bash
cd Steel-Industry-Energy-Consumption
```

**Step 3: Install the required dependencies**

```bash

pip install -r requirements.txt
```

**Step 4: Run the Streamlit application**

```bash
py -m streamlit run app.py
```
<h3>📷8. Application</h3> 
<img width="518" height="727" alt="image" src="https://github.com/user-attachments/assets/f592cb07-70f8-468f-aff5-2fd5d7ffca61" />

<h3>✍️Author</h3>

 **Lini P M**
 
 **GitHub : Lini124**

