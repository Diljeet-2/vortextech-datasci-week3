import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# -------------------------
# Page Configuration
# -------------------------
st.set_page_config(
    page_title="Titanic Dashboard",
    page_icon="🚢",
    layout="wide"
)

# -------------------------
# Load Dataset
# -------------------------
df = pd.read_csv("titanic.csv")

# -------------------------
# Dashboard Title
# -------------------------
st.title("🚢 Titanic Dataset Interactive Dashboard")
st.write("Explore Titanic passenger data using interactive filters.")

# -------------------------
# Sidebar Filters
# -------------------------
st.sidebar.header("Filters")

# Filter 1 - Passenger Class
selected_class = st.sidebar.selectbox(
    "Select Passenger Class",
    sorted(df["Pclass"].unique())
)

# Filter 2 - Gender
selected_gender = st.sidebar.multiselect(
    "Select Gender",
    options=df["Sex"].unique(),
    default=df["Sex"].unique()
)

# Filter 3 - Age Slider
min_age = int(df["Age"].min())
max_age = int(df["Age"].max())

age_range = st.sidebar.slider(
    "Select Age Range",
    min_age,
    max_age,
    (min_age, max_age)
)

# -------------------------
# Apply Filters
# -------------------------
filtered_df = df[
    (df["Pclass"] == selected_class) &
    (df["Sex"].isin(selected_gender)) &
    (df["Age"] >= age_range[0]) &
    (df["Age"] <= age_range[1])
]

# ====================================================
# KPI Metric Cards
# ====================================================
st.markdown("### 📈 Key Performance Indicators")
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(label="Total Passengers", value=len(filtered_df))

with col2:
    survival_rate = filtered_df["Survived"].mean() * 100 if len(filtered_df) > 0 else 0
    st.metric(label="Survival Rate", value=f"{survival_rate:.2f}%")

with col3:
    avg_fare = filtered_df["Fare"].mean() if len(filtered_df) > 0 else 0
    st.metric(label="Average Fare", value=f"${avg_fare:.2f}")

st.divider()



st.subheader("1️⃣ Survival Count")

survival = filtered_df["Survived"].value_counts()

fig, ax = plt.subplots()

ax.bar(
    ["Not Survived", "Survived"],
    survival,
)

ax.set_ylabel("Passengers")

st.pyplot(fig)

# ====================================================
# Visualization 2
# Gender Distribution
# ====================================================

st.subheader("2️⃣ Gender Distribution")

gender = filtered_df["Sex"].value_counts()

fig, ax = plt.subplots()

ax.pie(
    gender,
    labels=gender.index,
    autopct="%1.1f%%"
)

st.pyplot(fig)

# ====================================================
# Visualization 3
# Fare Distribution
# ====================================================

st.subheader("3️⃣ Fare Distribution")

fig, ax = plt.subplots()

ax.hist(filtered_df["Fare"], bins=20)

ax.set_xlabel("Fare")

ax.set_ylabel("Frequency")

st.pyplot(fig)

# ====================================================
# Raw Data
# ====================================================

st.subheader("Filtered Data")

st.dataframe(filtered_df)

# ====================================================
# Download CSV
# ====================================================

@st.cache_data
def convert_df(df):
    return df.to_csv(index=False).encode('utf-8')

csv = convert_df(filtered_df)

st.download_button(
    label="⬇️ Download filtered data as CSV",
    data=csv,
    file_name='filtered_titanic_data.csv',
    mime='text/csv',
)
