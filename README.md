# 🫀 Heart Disease Risk Predictor

Heart Disease Risk Predictor is a machine learning web application built using Python, Streamlit, and Scikit-learn. It predicts the likelihood of heart disease based on clinical parameters and provides risk probability, prediction history, and interactive data visualizations through an intuitive dashboard.

## ✨ Features

- **Heart Disease Prediction:** Predict High Risk or Low Risk based on patient clinical parameters.
- **Risk Probability:** Display prediction probability with a visual progress bar.
- **Input Validation:** Validate Resting Blood Pressure (50–250 mm Hg) and Cholesterol (100–600 mg/dl).
- **Feature Alignment:** Automatically align input features with the original training columns.
- **Data Preprocessing:** Apply the saved StandardScaler before making predictions.
- **Prediction History:** Automatically store prediction records with timestamps in a CSV file.
- **Records Management:** View total predictions, High Risk cases, and Low Risk cases.
- **CSV Download:** Download prediction history for future reference.
- **Delete Records:** Clear previously saved prediction logs.
- **Analysis Dashboard:** Visualize risk distribution, age distribution by risk, and Cholesterol vs. Resting Blood Pressure.
- **Saved Model Artifacts:** Load the trained model, scaler, and feature columns using Joblib.

## 🛠️ Technologies Used

- Python
- Streamlit
- Scikit-learn
- Joblib
- Pandas
- NumPy
- Matplotlib
- Seaborn

## ⚙️ Installation & Setup

### 1. Install Required Software

Make sure the following software is installed on your system:

- Python
- Git
- Visual Studio Code

### 2. Create a Project Folder

- Create a new folder on your Desktop.
- Name it `Projects`.

### 3. Open the Folder in VS Code

- Open Visual Studio Code.
- Click on **File → Open Folder**.
- Select the `Projects` folder.

### 4. Open VS Code Terminal

- Click on **Terminal → New Terminal**.
- A terminal will open at the bottom of VS Code.

### 5. Clone the Repository

Run the following command:

```bash
git clone https://github.com/anshnegi2005/Heart-Disease-Risk-Predictor.git
```

### 6. Navigate to the Project Directory

```bash
cd Heart-Disease-Risk-Predictor
```

### 7. Create a Virtual Environment

```bash
python -m venv venv
```

### 8. Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

### 9. Install Dependencies

```bash
pip install -r requirements.txt
```

### 10. Verify Model Files

Make sure the following trained model files are available inside the `model` folder:

- `heart_model.pkl`
- `heart_scaler.pkl`
- `heart_columns.pkl`

The application automatically creates the `data` folder and `prediction.csv` file when the first prediction is saved.

### 11. Run the Application

```bash
streamlit run app.py
```

The application will open in your default browser:

```text
http://localhost:8501
```

## 🩺 Clinical Parameters

The model uses the following clinical parameters for heart disease risk estimation:

| Parameter | Description |
|---|---|
| Age | Patient's age |
| Sex | Patient's sex |
| Chest Pain Type | ATA, NAP, ASY, TA |
| Resting BP | Resting blood pressure |
| Cholesterol | Serum cholesterol level |
| Fasting BS | Fasting blood sugar |
| Resting ECG | Resting electrocardiogram results |
| Max HR | Maximum heart rate |
| Exercise Angina | Exercise-induced angina |
| Oldpeak | ST depression |
| ST Slope | Slope of the ST segment |

## 📊 Analysis & Visualization

The application provides interactive visualizations to analyze prediction records:

- **Risk Count:** Compare Low Risk and High Risk predictions.
- **Age Distribution by Risk:** Analyze age distribution across different risk categories.
- **Cholesterol vs. Resting BP:** Explore the relationship between cholesterol and resting blood pressure.

## 🔐 Security & Data Handling

- Virtual environments (`venv/`) and cache files are excluded using `.gitignore`.
- Prediction records are stored locally in `data/prediction.csv`.
- Trained model artifacts are loaded from the `model/` directory.
- No external database is required.
- Patient prediction records remain stored locally on the user's system.

**Disclaimer:** This application is developed for educational and risk estimation purposes only. It is not a substitute for professional medical advice, diagnosis, or treatment.

## 👨‍💻 Author

**Ansh Negi**

- GitHub: [@anshnegi2005](https://github.com/anshnegi2005)

---

⭐ If you find this project useful, consider giving it a star!
