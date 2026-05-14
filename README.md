# 🏡 California Real Estate Price Predictor

This project is an end-to-end Machine Learning application that predicts median house prices in California districts using housing-related features. The application is built using Python, Scikit-learn, and Streamlit.

Users can interact with a web-based interface, enter housing details, and receive real-time house price predictions powered by a trained Random Forest Regression model.

---

# 🚀 Project Features

✅ Interactive Streamlit Web Application  
✅ Real-Time House Price Prediction  
✅ Feature Engineering Included  
✅ Data Scaling with StandardScaler  
✅ Hyperparameter Tuned Random Forest Model  
✅ Clean UI with Sidebar Inputs  
✅ End-to-End Machine Learning Workflow  

---

# 📊 Dataset Information

The project uses the California Housing dataset available from Scikit-learn.

### Features Used

- Median_Income
- House_Age
- Avg_Rooms
- Avg_Bedrooms
- Population_Count
- Avg_Occupancy
- Latitude
- Longitude
- rooms_per_person
- Bedrooms_per_room

### Target Variable

- House_Price

---

# 🛠️ Tech Stack & Libraries

## Programming Language
- Python 3

## Libraries Used
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Joblib
- Matplotlib
- Seaborn

---

# 📂 Project Structure

```bash
Real-Estate-Prediction/
│
├── app.py
├── final_model.joblib
├── scaler.joblib
├── California_Housing.ipynb
├── requirements.txt
├── README.md
└── venv/
```

---

# ⚙️ Installation & Setup

## Step 1: Clone or Download Project

```bash
git clone <your-github-repository-link>
```

OR download ZIP manually.

---

## Step 2: Create Virtual Environment

### Windows

```bash
python -m venv venv
```

### Activate Environment

```bash
venv\Scripts\activate
```

---

# 📦 Install Required Libraries

## Create requirements.txt

Run:

```bash
pip freeze > requirements.txt
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# ▶️ Run the Streamlit Application

Inside project folder run:

```bash
streamlit run app.py
```

---

# 🌐 Application Workflow

1. User enters housing details from sidebar.
2. Input data is converted into a DataFrame.
3. Feature engineering is applied.
4. Data is scaled using StandardScaler.
5. Random Forest model predicts house price.
6. Final prediction is displayed in currency format.

---

# 🤖 Machine Learning Workflow

## Data Preprocessing
- Data Cleaning
- Feature Renaming
- Feature Engineering
- Scaling

## Model Training
- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor

## Model Optimization
- Hyperparameter Tuning using GridSearchCV

## Final Model
- Optimized Random Forest Regressor

---

# 📈 Model Features

The model uses engineered features like:

```python
rooms_per_person
Bedrooms_per_room
```

These features improve prediction performance.

---

# 💰 Example Prediction

```text
The predicted median house price is: $453,000
```

---

# 🎯 Future Improvements

- Deploy on Streamlit Cloud
- Add Interactive Charts
- Add Batch CSV Prediction
- Add Location-Based Visualization
- Improve UI Design

---

# 👨‍💻 Author

Developed as an end-to-end Machine Learning Project using Python and Streamlit.

---

# 📌 How to Stop the App

In terminal press:

```bash
CTRL + C
```

---

# ⭐ Conclusion

This project demonstrates the complete workflow of a Machine Learning regression project, including data preprocessing, feature engineering, model training, hyperparameter tuning, model saving, and deployment using Streamlit.

It is a beginner-friendly but professional portfolio project for Machine Learning and Data Science.
