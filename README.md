# Simple-Linear-Regression
# 📊 Simple Linear Regression (End-to-End Project)

This repository demonstrates an **end-to-end implementation of Simple Linear Regression** using Python.  
The project covers data preprocessing, visualization, model training, saving the model, and deploying it using Flask.

---

## 📌 What is Simple Linear Regression?
Simple Linear Regression is a **supervised machine learning algorithm** that models the relationship between a **single independent variable (X)** and a **dependent variable (Y)** by fitting a straight line:

\[
Y = mX + c
\]

- **X** → Input / Predictor (e.g., Age, Years of Experience)  
- **Y** → Output / Target (e.g., Salary, Premium)  
- **m** → Slope of the line (impact of X on Y)  
- **c** → Intercept (value of Y when X = 0)  

The goal is to predict Y for unseen values of X.

---

## ⚙️ Libraries Used

### 🐼 pandas  
Pandas is a powerful Python library for **data manipulation and analysis**.  
It provides easy-to-use data structures like **DataFrames** to handle tabular data.  
With pandas, we can quickly clean, filter, and transform datasets for machine learning.

### 🔢 numpy  
NumPy is a library for **numerical computing** in Python.  
It provides fast and efficient operations on **arrays and matrices**.  
In machine learning, NumPy is essential for mathematical calculations and linear algebra operations.

### 📈 matplotlib  
Matplotlib is a **data visualization library** in Python.  
It allows us to create **graphs and plots** to better understand our dataset.  
In this project, we use it to plot scatter plots and regression lines.

### 🤖 scikit-learn  
Scikit-learn is one of the most popular **machine learning libraries** in Python.  
It provides simple and efficient tools for data analysis and predictive modeling.  
Here, we use it to train and evaluate our **Linear Regression model**.

### 💾 pickle  
Pickle is a Python library used for **object serialization**.  
It allows us to save trained machine learning models to a file.  
Later, we can load the saved model back without retraining it.

### 🌐 flask  
Flask is a **lightweight web framework** in Python.  
It is used to build web applications and deploy machine learning models.  
In this project, Flask is used to connect the trained model with an HTML frontend.

---

## 📂 Project Workflow
1. **Import Libraries** → Load required libraries for data analysis and ML.  
2. **Load Dataset** → Read data using `pandas`.  
3. **Data Preprocessing** → Clean missing values and prepare features/target.  
4. **Data Visualization** → Use `matplotlib` to visualize the relationship between X and Y.  
5. **Model Training** → Train a **Linear Regression model** from `scikit-learn`.  
6. **Model Evaluation** → Check accuracy using metrics like **R² Score** and visualize the regression line.  
7. **Save Model** → Store the trained model using `pickle`.  
8. **Deploy Model** → Use **Flask** with an HTML page to take user input and return predictions.  

---

## 🚀 How to Run the Project

### 🔹 1. Clone the Repository
```bash
git clone https://github.com/<your-username>/simple-linear-regression.git
cd simple-linear-regression
