🫀 Heart Disease Risk Predictor
Heart Disease Risk Predictor is a machine learning web application built using Python, Streamlit, and Scikit-learn. It estimates a patient's heart disease risk from clinical parameters, validates inputs, logs predictions to CSV, and displays interactive analysis charts.
✨ Features
- Predict Dashboard: Estimate High Risk or Low Risk along with a risk probability progress bar.
- Input Validation: Validates Resting BP (50–250 mm Hg) and Cholesterol (100–600 mg/dl) before running inference.
- Feature Alignment: Maps inputs to the exact training feature columns and applies the saved scaler.
- Auto CSV Logging: Saves every prediction with a timestamp to `data/prediction.csv`.
- CSV Records: View total scans, High Risk count, Low Risk count, download CSV, or delete logs.
- Analysis Dashboard: Visualize Risk Count, Age by Risk, and Cholesterol vs. Resting BP.
- Model Artifacts: Loads `heart_model.pkl`, `heart_scaler.pkl`, and `heart_columns.pkl` from the `model/` folder.
🛠️ Technologies Used
- Python
- Streamlit
- Scikit-learn
- Joblib
- Pandas
- Matplotlib
- Seaborn
⚙️ Installation & Setup
1. Install Required Software
Make sure the following software is installed:
- Python
- Git
- Visual Studio Code
2. Create a Project Folder
- Create a new folder on your Desktop.
- Name it Projects.
3. Open the Folder in VS Code
- Open Visual Studio Code.
- Click on File → Open Folder.
- Select the Projects folder.
4. Open VS Code Terminal
- Click on Terminal → New Terminal.
- A terminal will open at the bottom of VS Code.
5. Clone the Repository
Run this command in the VS Code terminal:
git clone https://github.com/anshnegi2005/Heart-Disease-Risk-Predictor.git
6. Navigate to the Project Directory
cd Heart-Disease-Risk-Predictor
7. Create a Virtual Environment
python -m venv venv
8. Activate the Virtual Environment
Windows:
venv\Scripts\activate
9. Install Dependencies
pip install -r requirements.txt
10. Verify Model Files
Make sure these files are present inside the `model` folder:
- model/heart_model.pkl
- model/heart_scaler.pkl
- model/heart_columns.pkl
The application automatically creates the `data` folder and `data/prediction.csv` when the first prediction is saved.
11. Run the Application
streamlit run app.py
The application will open in your browser at:
http://localhost:8501
🩺 Clinical Inputs Used
- Age, Sex, Chest Pain Type (ATA, NAP, ASY, TA)
- Resting BP, Cholesterol, Fasting BS
- Resting ECG, Max HR, Exercise Angina, Oldpeak, ST Slope
📊 Analysis & Visualization
Heart Disease Risk Predictor provides visualizations for:
- Risk Count (Low Risk vs. High Risk)
- Age Distribution by Risk
- Cholesterol vs. Resting BP
🔐 Security & Data Handling
- Virtual environments (`venv/`) and cache files are excluded using `.gitignore`.
- Prediction logs in `data/prediction.csv` are generated locally for tracking.
- Disclaimer: This app is for educational and risk estimation purposes only, not medical diagnosis.
👨‍💻 Author
Ansh Negi
GitHub: @anshnegi2005
⭐ If you find this project useful, consider giving it a star!
