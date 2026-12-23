from datetime import datetime
import os
import joblib
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import streamlit as st

st.set_page_config(
    page_title="Heart Disease Risk Predictor", page_icon="🫀", layout="wide"
)

plt.rcParams.update({
    "figure.facecolor": "#11161f",
    "axes.facecolor": "#11161f",
    "axes.edgecolor": "#484f58",
    "axes.linewidth": 1.0,
    "axes.labelcolor": "#f0f6fc",
    "xtick.color": "#e6edf3",
    "ytick.color": "#e6edf3",
    "text.color": "#f0f6fc",
    "grid.color": "#262c36",
    "grid.linestyle": "--",
    "grid.alpha": 0.7,
})
sns.set_theme(
    style="darkgrid",
    rc={
        "figure.facecolor": "#11161f",
        "axes.facecolor": "#11161f",
        "axes.edgecolor": "#484f58",
        "axes.labelcolor": "#f0f6fc",
        "xtick.color": "#e6edf3",
        "ytick.color": "#e6edf3",
        "text.color": "#f0f6fc",
        "grid.color": "#262c36",
    },
)


st.markdown(
    """
    <style>
    .stApp {
        background: radial-gradient(circle at top left, #241422 0%, #0d1117 45%, #090c10 100%);
        color: #f0f6fc;
    }
    .hero-box {
        background: linear-gradient(120deg, rgba(255,75,75,0.18), rgba(99,102,241,0.14));
        border: 1px solid rgba(255, 255, 255, 0.12);
        border-radius: 18px;
        padding: 24px 28px;
        margin-bottom: 20px;
    }
    .hero-title {
        margin: 0;
        font-size: 2rem;
        font-weight: 700;
        letter-spacing: -0.5px;
    }
    .hero-box p {
        margin: 6px 0 0 0;
        color: #c9d1d9;
        font-size: 0.98rem;
    }
    .card-title {
        font-size: 1.05rem;
        font-weight: 600;
        color: #ff7b7b;
        margin-bottom: 10px;
    }
    .result-high {
        background: rgba(248, 81, 73, 0.14);
        border: 1px solid rgba(248, 81, 73, 0.45);
        border-radius: 14px;
        padding: 18px;
    }
    .result-low {
        background: rgba(46, 160, 67, 0.14);
        border: 1px solid rgba(46, 160, 67, 0.45);
        border-radius: 14px;
        padding: 18px;
    }
    .result-heading {
        font-size: 1.25rem;
        font-weight: 700;
        margin-bottom: 6px;
    }
    div.stButton > button {
        border-radius: 10px;
        height: 46px;
        font-weight: 600;
        border: none;
        background: linear-gradient(90deg, #ff4b4b, #ff7a59);
        color: white;
    }
    div.stButton > button:hover {
        filter: brightness(1.08);
    }
    </style>
    """,
    unsafe_allow_html=True,
)

os.makedirs("data", exist_ok=True)
CSV_PATH = "data/prediction.csv"

MODEL_DIR = "model"
model = joblib.load(os.path.join(MODEL_DIR, "heart_model.pkl"))
scaler = joblib.load(os.path.join(MODEL_DIR, "heart_scaler.pkl"))
feature_columns = list(joblib.load(os.path.join(MODEL_DIR, "heart_columns.pkl")))


st.markdown(
    """
    <div class="hero-box">
        <div class="hero-title">🫀 Heart Disease Risk Predictor</div>
        <p>Heart Attack / Disease Risk Estimation • Input Validation & Auto CSV Logger</p>
    </div>
    """,
    unsafe_allow_html=True,
)

tab1, tab2, tab3 = st.tabs(["✨ Predict", "📁 CSV Records", "📊 View Analysis"])


with tab1:
  left, right = st.columns(2, gap="large")

  with left:
    with st.container(border=True):
      st.markdown(
          '<div class="card-title">Patient Profile</div>',
          unsafe_allow_html=True,
      )
      c1, c2 = st.columns(2)
      age = c1.number_input("Age", 1, 120, 45)
      sex = c2.selectbox("Sex", ["M", "F"])
      resting_bp = c1.number_input("Resting BP (50 - 250)", value=120)
      cholesterol = c2.number_input("Cholesterol (100 - 600)", value=200)
      chest_pain = st.selectbox("Chest Pain Type", ["ATA", "NAP", "ASY", "TA"])
      fasting_bs = st.selectbox(
          "Fasting BS > 120 mg/dl",
          [0, 1],
          format_func=lambda v: "Yes (1)" if v == 1 else "No (0)",
      )

  with right:
    with st.container(border=True):
      st.markdown(
          '<div class="card-title">Clinical Vitals</div>',
          unsafe_allow_html=True,
      )
      c1, c2 = st.columns(2)
      max_hr = c1.number_input("Max HR", 50, 220, 150)
      oldpeak = c2.number_input("Oldpeak", -3.0, 7.0, 1.0, step=0.1)
      resting_ecg = st.selectbox("Resting ECG", ["Normal", "ST", "LVH"])
      exercise_angina = st.selectbox(
          "Exercise Angina",
          ["N", "Y"],
          format_func=lambda v: "Yes (Y)" if v == "Y" else "No (N)",
      )
      st_slope = st.selectbox("ST Slope", ["Up", "Flat", "Down"])

  st.write("")
  if st.button("Predict & Save to CSV", use_container_width=True):
    if resting_bp < 50 or resting_bp > 250:
      st.error(
          "❌ Error: Resting BP 50 se kam aur 250 se zyada nahi ho sakta! Kripya"
          " sahi value daalein."
      )
    elif cholesterol < 100 or cholesterol > 600:
      st.error(
          "❌ Error: Cholesterol 100 se kam aur 600 se zyada nahi ho sakta!"
          " Kripya sahi value daalein."
      )
    else:
      x = pd.DataFrame([{
          "Age": age,
          "RestingBP": resting_bp,
          "Cholesterol": cholesterol,
          "FastingBS": fasting_bs,
          "MaxHR": max_hr,
          "Oldpeak": oldpeak,
          "Sex_M": 1 if sex == "M" else 0,
          "ChestPainType_ATA": 1 if chest_pain == "ATA" else 0,
          "ChestPainType_NAP": 1 if chest_pain == "NAP" else 0,
          "ChestPainType_TA": 1 if chest_pain == "TA" else 0,
          "RestingECG_Normal": 1 if resting_ecg == "Normal" else 0,
          "RestingECG_ST": 1 if resting_ecg == "ST" else 0,
          "ExerciseAngina_Y": 1 if exercise_angina == "Y" else 0,
          "ST_Slope_Flat": 1 if st_slope == "Flat" else 0,
          "ST_Slope_Up": 1 if st_slope == "Up" else 0,
      }])

      for col in feature_columns:
        if col not in x.columns:
          x[col] = 0
      x = x[feature_columns]

      x_scaled = scaler.transform(x)
      pred = int(model.predict(x_scaled)[0])
      result = "High Risk" if pred == 1 else "Low Risk"

      st.write("")
      if pred == 1:
        st.markdown(
            '<div class="result-high"><div class="result-heading">🚨 High Heart Attack / Disease Risk</div><p>Model ke hisaab se heart attack ya heart disease ka risk zyada hai. Doctor se checkup karwana chahiye.</p></div>',
            unsafe_allow_html=True,
        )
      else:
        st.markdown(
            '<div class="result-low"><div class="result-heading">✅ Low Heart Attack / Disease Risk</div><p>Model ke hisaab se abhi high heart attack risk ka signal nahi mila hai, par regular checkup zaroori hai.</p></div>',
            unsafe_allow_html=True,
        )

      st.caption(
          "Note: Ye ML model sirf risk estimation ke liye hai, medical diagnosis"
          " ke liye nahi."
      )

      if hasattr(model, "predict_proba"):
        prob = float(model.predict_proba(x_scaled)[0][1])
        st.write("")
        st.caption(f"Risk Probability: **{prob * 100:.1f}%**")
        st.progress(min(max(prob, 0.0), 1.0))

      row = pd.DataFrame([{
          "Time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
          "Age": age,
          "Sex": sex,
          "ChestPainType": chest_pain,
          "RestingBP": resting_bp,
          "Cholesterol": cholesterol,
          "FastingBS": fasting_bs,
          "RestingECG": resting_ecg,
          "MaxHR": max_hr,
          "ExerciseAngina": exercise_angina,
          "Oldpeak": oldpeak,
          "ST_Slope": st_slope,
          "Prediction": pred,
          "Result": result,
      }])
      row.to_csv(
          CSV_PATH, mode="a", header=not os.path.exists(CSV_PATH), index=False
      )
      st.toast("Saved to data/prediction.csv")


with tab2:
  if os.path.exists(CSV_PATH):
    df_log = pd.read_csv(CSV_PATH)

    m1, m2, m3 = st.columns(3)
    m1.metric("Total Scans", len(df_log))
    m2.metric("High Risk", int((df_log["Prediction"] == 1).sum()))
    m3.metric("Low Risk", int((df_log["Prediction"] == 0).sum()))

    st.dataframe(df_log, use_container_width=True, hide_index=True)

    d1, d2 = st.columns(2)
    d1.download_button(
        "⬇️ Download CSV",
        df_log.to_csv(index=False).encode("utf-8"),
        "prediction.csv",
        "text/csv",
        use_container_width=True,
    )
    if d2.button("🗑️ Delete CSV", use_container_width=True):
      os.remove(CSV_PATH)
      st.rerun()
  else:
    st.info("Abhi `data/prediction.csv` empty hai. Pehle ek prediction run karo.")


with tab3:
  if os.path.exists(CSV_PATH):
    df_viz = pd.read_csv(CSV_PATH)
    palette = {"Low Risk": "#2ea043", "High Risk": "#f85149"}
    order = ["Low Risk", "High Risk"]

    c_left, c_right = st.columns(2, gap="large")

    with c_left:
      st.subheader("Risk Count")
      fig, ax = plt.subplots(figsize=(6, 4), facecolor="#11161f")
      sns.countplot(
          data=df_viz,
          x="Result",
          hue="Result",
          order=order,
          palette=palette,
          legend=False,
          ax=ax,
      )
      for container in ax.containers:
        ax.bar_label(container, color="#f0f6fc", padding=4, fontsize=10)
      ax.set_xlabel("Risk Category", color="#f0f6fc", fontsize=10, labelpad=8)
      ax.set_ylabel("Patients", color="#f0f6fc", fontsize=10, labelpad=8)
      ax.tick_params(colors="#e6edf3", labelsize=10)
      sns.despine(ax=ax)
      fig.tight_layout()
      st.pyplot(fig, use_container_width=True)
      plt.close(fig)

    with c_right:
      st.subheader("Age by Risk")
      fig, ax = plt.subplots(figsize=(6, 4), facecolor="#11161f")
      sns.boxplot(
          data=df_viz,
          x="Result",
          y="Age",
          hue="Result",
          order=order,
          palette=palette,
          legend=False,
          ax=ax,
      )
      ax.set_xlabel("Risk Category", color="#f0f6fc", fontsize=10, labelpad=8)
      ax.set_ylabel("Age (years)", color="#f0f6fc", fontsize=10, labelpad=8)
      ax.tick_params(colors="#e6edf3", labelsize=10)
      sns.despine(ax=ax)
      fig.tight_layout()
      st.pyplot(fig, use_container_width=True)
      plt.close(fig)

    st.subheader("Cholesterol vs Resting BP")
    fig, ax = plt.subplots(figsize=(11, 4.2), facecolor="#11161f")
    sns.scatterplot(
        data=df_viz,
        x="RestingBP",
        y="Cholesterol",
        hue="Result",
        hue_order=order,
        palette=palette,
        s=100,
        alpha=0.92,
        edgecolor="#f0f6fc",
        linewidth=0.6,
        ax=ax,
    )
    ax.set_xlabel("Resting BP (mm Hg)", color="#f0f6fc", fontsize=10, labelpad=8)
    ax.set_ylabel("Cholesterol (mg/dl)", color="#f0f6fc", fontsize=10, labelpad=8)
    ax.tick_params(colors="#e6edf3", labelsize=10)
    leg = ax.legend(
        title="Risk Status",
        facecolor="#0d1117",
        edgecolor="#484f58",
        labelcolor="#f0f6fc",
    )
    if leg and leg.get_title():
      leg.get_title().set_color("#f0f6fc")
    sns.despine(ax=ax)
    fig.tight_layout()
    st.pyplot(fig, use_container_width=True)
    plt.close(fig)
  else:
    st.info("Charts dekhne ke liye pehle kam se kam ek prediction save karo.")