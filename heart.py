import streamlit as st
import pandas as pd
import numpy as np
import joblib
import matplotlib.pyplot as plt
import seaborn as sns

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Heart Disease Prediction Dashboard", layout="wide")

# ---------------- LOAD MODEL & DATA ----------------
model = joblib.load("KNN_heart.pkl")
scaler = joblib.load("heart_scaler.pkl")
columns = joblib.load("heart_columns.pkl")
df = pd.read_csv("heart.csv")

df.columns = df.columns.str.strip()

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
    .main {
        background-color: #f2f7fc;
    }
    .metric-card {
        background-color: #dceeff;
        padding: 20px;
        border-radius: 15px;
        text-align: center;
        box-shadow: 2px 2px 8px rgba(0,0,0,0.1);
        margin: 10px;
    }
    .metric-value {
        font-size: 28px;
        color: #0b5394;
        font-weight: bold;
    }
    .metric-label {
        font-size: 14px;
        color: #333;
    }
    .stTabs [role="tablist"] {
        justify-content: center;
    }
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR INPUTS ----------------
st.sidebar.header("🩺 Enter Patient Details")

age = st.sidebar.slider("Age", 18, 100, 40)
sex = st.sidebar.selectbox("Sex", ["M", "F"])
chest_pain = st.sidebar.selectbox("Chest Pain Type", ["ATA", "NAP", "TA"])
resting_bp = st.sidebar.number_input("Resting BP (mmHg)", 80, 200, 120)
cholesterol = st.sidebar.number_input("Cholesterol (mg/dl)", 100, 600, 200)
fasting_bs = st.sidebar.selectbox("Fasting BS >120 mg/dl", ["True", "False"])
resting_ecg = st.sidebar.selectbox("Resting ECG", ["Normal", "ST"])
max_hr = st.sidebar.slider("Max Heart Rate", 50, 220, 150)
exercise_angina = st.sidebar.selectbox("Exercise Angina", ["Y", "N"])
oldpeak = st.sidebar.slider("Oldpeak", 0.0, 6.0, 1.0)
st_slope = st.sidebar.selectbox("ST Slope", ["Up", "Flat"])

# ---------------- MODEL INPUT ----------------
raw_input = {
    'Age': age,
    'RestingBP': resting_bp,
    'Cholesterol': cholesterol,
    'MaxHR': max_hr,
    'Oldpeak': oldpeak,
    'Sex_M': 1 if sex == "M" else 0,
    'ChestPainType_ATA': 1 if chest_pain == "ATA" else 0,
    'ChestPainType_NAP': 1 if chest_pain == "NAP" else 0,
    'ChestPainType_TA': 1 if chest_pain == "TA" else 0,
    'RestingECG_Normal': 1 if resting_ecg == "Normal" else 0,
    'RestingECG_ST': 1 if resting_ecg == "ST" else 0,
    'FastingBS': 1 if fasting_bs == "True" else 0,
    'ExerciseAngina_Y': 1 if exercise_angina == "Y" else 0,
    'ST_Slope_Up': 1 if st_slope == "Up" else 0,
    'ST_Slope_Flat': 1 if st_slope == "Flat" else 0
}
input_df = pd.DataFrame([raw_input])

# Ensure matching columns
for col in columns:
    if col not in input_df.columns:
        input_df[col] = 0
input_df = input_df[columns]

# ---------------- PREDICTION ----------------
scaled_input = scaler.transform(input_df)
prediction = model.predict(scaled_input)[0]
confidence = np.max(model.predict_proba(scaled_input)) if hasattr(model, "predict_proba") else np.nan

# ---------------- DASHBOARD HEADER ----------------
st.markdown("<h1 style='text-align:center;color:#e63946;'>❤️ Heart Disease Prediction Dashboard</h1>", unsafe_allow_html=True)
st.markdown("---")

# ---------------- KPI SECTION ----------------
col1, col2, col3, col4 = st.columns(4)
col1.markdown(f"<div class='metric-card'><div class='metric-label'>Avg. Cholesterol</div><div class='metric-value'>{df['Cholesterol'].mean():.0f}</div></div>", unsafe_allow_html=True)
col2.markdown(f"<div class='metric-card'><div class='metric-label'>Avg. Blood Pressure</div><div class='metric-value'>{df['RestingBP'].mean():.0f}</div></div>", unsafe_allow_html=True)
col3.markdown(f"<div class='metric-card'><div class='metric-label'>Avg. Max Heart Rate</div><div class='metric-value'>{df['MaxHR'].mean():.0f}</div></div>", unsafe_allow_html=True)
col4.markdown(f"<div class='metric-card'><div class='metric-label'>Positive Heart Patients</div><div class='metric-value'>{df['HeartDisease'].sum()}</div></div>", unsafe_allow_html=True)

st.markdown("---")

# ---------------- PREDICTION OUTPUT ----------------
col1, col2 = st.columns(2)

with col1:
    st.subheader("🧠 Prediction Result")
    if prediction == 1:
        st.error("🚨 The person is **likely** to have heart disease.")
    else:
        st.success("✅ The person is **unlikely** to have heart disease.")
    if not np.isnan(confidence):
        st.metric("Confidence", f"{confidence*100:.2f}%")

with col2:
    st.subheader("📋 Input Summary")
    st.dataframe(input_df.T.rename(columns={0: "Value"}))

# ---------------- VISUALIZATIONS ----------------
st.markdown("---")
st.subheader("📊 Key Health Insights")

tab1, tab2, tab3 = st.tabs(["Overview", "Chest Pain Analysis", "ECG & Stress"])

with tab1:
    c1, c2, c3 = st.columns(3)

    with c1:
        fig, ax = plt.subplots()
        sns.histplot(data=df, x="MaxHR", hue="HeartDisease", multiple="stack", ax=ax)
        ax.set_title("Thalassemia vs Target")
        st.pyplot(fig)

    with c2:
        df["AgeGroup"] = pd.cut(df["Age"], bins=[0,40,55,100], labels=["Young Age","Middle Age","Old Age"])
        fig, ax = plt.subplots()
        df["AgeGroup"].value_counts().plot.pie(autopct="%1.1f%%", ax=ax, colors=sns.color_palette("pastel"))
        ax.set_ylabel("")
        ax.set_title("Target vs Age Bin")
        st.pyplot(fig)

    with c3:
        grouped = df.groupby("FastingBS")[["RestingBP","Cholesterol"]].mean()
        grouped.plot(kind="barh", ax=plt.gca(), color=["#5DADE2","#F1948A"])
        plt.title("Avg BP & Cholesterol by Fasting BS")
        st.pyplot(plt)

with tab2:
    c1, c2 = st.columns(2)
    with c1:
        fig, ax = plt.subplots()
        sns.lineplot(data=df, x="ChestPainType", y="Age", hue="Sex", marker="o", ax=ax)
        ax.set_title("Variation of Chest Pain vs Sex")
        st.pyplot(fig)

    with c2:
        fig, ax = plt.subplots()
        sns.barplot(data=df, x="RestingECG", y="Oldpeak", hue="HeartDisease", ax=ax)
        ax.set_title("Oldpeak by ECG & Target")
        st.pyplot(fig)

with tab3:
    fig, ax = plt.subplots()
    df_group = df.groupby("AgeGroup")[["RestingBP","MaxHR","Cholesterol"]].mean().reset_index()
    df_group.plot(x="AgeGroup", kind="bar", ax=ax)
    plt.title("Age Group vs Avg BP, MaxHR & Cholesterol")
    st.pyplot(fig)

st.markdown("---")
st.caption("💡 Developed by Shivam | ML Heart Disease Dashboard")









