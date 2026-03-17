import streamlit as st
import pandas as pd
import plotly.express as px

# --- Configuration ---
st.set_page_config(page_title="Traffic Insight (CSV Version)", layout="wide")

# --- Optimized Data Loading ---
@st.cache_data
def load_data():
    # Loading the engineered CSV from Day 2
    df = pd.read_csv("Traffic_Violations_Cleaned_Engineered_Day2.csv", low_memory=False)
    df["Date Of Stop"] = pd.to_datetime(df["Date Of Stop"], errors='coerce')
    return df

# Load the data
with st.spinner('Loading 2 million rows from CSV...'):
    df = load_data()

# --- Dashboard Title ---
st.title("🚦 Traffic Violations Insight System (CSV Edition)")
st.markdown("--- Powered by Cleaned CSV Data ---")

# --- Sidebar Filters ---
st.sidebar.header("Filters")
agencies = st.sidebar.multiselect("Select Agency", options=df["Agency"].unique().tolist(), default=df["Agency"].unique().tolist())
genders = st.sidebar.multiselect("Select Gender", options=df["Gender"].unique().tolist(), default=df["Gender"].unique().tolist())

# Apply Filters
df_filtered = df[(df["Agency"].isin(agencies)) & (df["Gender"].isin(genders))]

# --- Key Metrics (KPIs) ---
st.header("Key Metrics")
col1, col2, col3 = st.columns(3)
col1.metric("Total Violations", f"{len(df_filtered):,}")
col2.metric("Accidents", f"{df_filtered['Accident'].sum():,}")
col3.metric("DUI Cases", f"{df_filtered['ViolationCategory'].value_counts().get('DUI', 0):,}")

# --- Visual Analytics ---
st.header("Visual Analytics")
c1, c2 = st.columns(2)

with c1:
    # 1. Violation Distribution (Pie Chart)
    cat_counts = df_filtered["ViolationCategory"].value_counts().reset_index()
    cat_counts.columns = ["Category", "Count"]
    fig1 = px.pie(cat_counts, values='Count', names='Category', title="Violation Distribution")
    st.plotly_chart(fig1, use_container_width=True)

with c2:
    # 2. Violations by Day of Week
    day_counts = df_filtered["DayOfWeek"].value_counts().reset_index()
    day_counts.columns = ["Day", "Count"]
    order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    fig2 = px.bar(day_counts, x="Day", y="Count", title="Violations by Day", category_orders={"Day": order})
    st.plotly_chart(fig2, use_container_width=True)

# 3. Demographic Analysis
st.subheader("Demographic Analysis: Violations by Race")
race_counts = df_filtered["Race"].value_counts().reset_index()
race_counts.columns = ["Race", "Count"]
fig3 = px.bar(race_counts, x="Count", y="Race", orientation='h', title="Violations by Race", color="Race")
st.plotly_chart(fig3, use_container_width=True)
