# 🫀 Heart Disease Risk Predictor

An interactive **Machine Learning web application** built with **Streamlit** that predicts the risk of heart disease based on patient clinical parameters. It features real-time input validation, risk probability estimation, automatic CSV logging, and interactive data visualizations.

---

## ✨ Key Features

- **Real-Time Risk Prediction:** Predicts **High Risk** or **Low Risk** with a probability progress bar using a pre-trained ML model and scaler.
- **Input Validation:** Built-in checks for critical vitals (Resting BP between 50–250 mm Hg and Cholesterol between 100–600 mg/dl).
- **Automatic CSV Logging:** Every prediction is automatically saved with a timestamp to `data/prediction.csv`.
- **CSV Records Management:** View summary metrics (Total Scans, High Risk, Low Risk), inspect saved records, download the CSV, or clear logs with one click.
- **Interactive Analysis Dashboard:** Dark-themed visualizations using Matplotlib & Seaborn (Risk Count, Age Distribution by Risk, and Cholesterol vs. Resting BP).

---

## 🛠️ Tech Stack

- **Frontend / Web App:** Streamlit
- **Data Manipulation:** Pandas
- **Machine Learning & Serialization:** Scikit-learn, Joblib
- **Data Visualization:** Matplotlib, Seaborn

---

## 📂 Project Structure

```text
heart-disease-predictor/
├── app.py                  # Main Streamlit application
├── requirements.txt        # Python dependencies
├── model/                  # Saved ML artifacts
│   ├── heart_model.pkl
│   ├── heart_scaler.pkl
│   └── heart_columns.pkl
├── data/                   # Auto-generated prediction logs
│   └── prediction.csv
└── README.md               # Project documentation
```

---

## 🚀 Setup & Installation Guide (VS Code)

Follow these step-by-step instructions to set up and run the project locally:

### 1. Create or Clone the Project Folder
Create a new folder named `heart-disease-predictor` (or clone this repository from GitHub) and place all the files (`app.py`, `requirements.txt`, and the `model/` folder) inside it.

```bash
git clone [https://github.com/](https://github.com/)<your-username>/heart-disease-predictor.git
```

### 2. Open the Project in VS Code
1. Launch **VS Code**.
2. Go to **File → Open Folder...**
3. Select your `heart-disease-predictor` folder and click **Select Folder**.

### 3. Open the Integrated Terminal & Run Commands
Open the terminal in VS Code using **`Ctrl + ~`** (or **Terminal → New Terminal**), then run the following commands one by one:

**Step A: Create and activate a virtual environment (Recommended)**
- On **Windows**:
  ```bash
  python -m venv .venv
  .venv\Scripts\activate
  ```
- On **macOS / Linux**:
  ```bash
  python3 -m venv .venv
  source .venv/bin/activate
  ```

**Step B: Install required dependencies**
```bash
pip install -r requirements.txt
```
*(If you don't have a `requirements.txt` file yet, install them directly:)*
```bash
pip install streamlit pandas joblib scikit-learn matplotlib seaborn
```

**Step C: Run the Streamlit app**
```bash
streamlit run app.py
```

The app will automatically open in your default browser at `http://localhost:8501`.

---

## 🖥️ How to Use

1. **✨ Predict:** Enter patient profile details and clinical vitals, then click **Predict & Save to CSV**.
2. **📁 CSV Records:** Track total scans, inspect the prediction history table, download the dataset, or delete old logs.
3. **📊 View Analysis:** Explore visual trends across all logged predictions.

---

## ⚠️ Disclaimer

This application is built strictly for **educational and risk estimation purposes** using machine learning. It is **not** a substitute for professional medical advice, diagnosis, or treatment. Always consult a qualified healthcare provider for medical concerns.

---

## 👨‍💻 Author

**Ansh Singh Negi**  
Aspiring Data Analyst & Machine Learning Engineer
