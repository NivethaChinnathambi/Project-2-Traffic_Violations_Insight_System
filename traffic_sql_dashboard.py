import streamlit as st
import pandas as pd
import plotly.express as px
from sqlalchemy import create_engine

# --- Configuration ---
st.set_page_config(page_title="Traffic SQL Dashboard", layout="wide")

# --- MySQL Connection ---
# Using the proven connection string from your migration
engine = create_engine('mysql+mysqlconnector://root:MahatMahisha%4024@localhost/traffic_db')

# --- Data Loading with SQL ---
@st.cache_data
def load_data_from_sql():
    # This pulls data directly from your new MySQL table
    query = "SELECT * FROM violations"
    df = pd.read_sql(query, engine)
    # Ensure Date is correct format
    df["Date Of Stop"] = pd.to_datetime(df["Date Of Stop"], errors='coerce')
    return df

# Load the data
with st.spinner('Connecting to MySQL and fetching 2 million rows...'):
    df = load_data_from_sql()

# --- Dashboard UI ---
st.title("🚦 Traffic Violations Insight System (SQL Edition)")
st.markdown("--- Powered by MySQL Database ---")

# --- Sidebar Filters ---
st.sidebar.header("Dashboard Filters")
agencies = st.sidebar.multiselect("Select Agency", options=df["Agency"].unique().tolist(), default=df["Agency"].unique().tolist())
genders = st.sidebar.multiselect("Select Gender", options=df["Gender"].unique().tolist(), default=df["Gender"].unique().tolist())

# Apply Filters
df_filtered = df[(df["Agency"].isin(agencies)) & (df["Gender"].isin(genders))]

# --- Key Metrics (KPIs) ---
st.header("Key Performance Indicators")
col1, col2, col3 = st.columns(3)
col1.metric("Total Violations", f"{len(df_filtered):,}")
col2.metric("Accidents", f"{df_filtered['Accident'].sum():,}")
col3.metric("DUI Cases", f"{df_filtered['ViolationCategory'].value_counts().get('DUI', 0):,}")

# --- Visualizations ---
st.header("Visual Analytics")
c1, c2 = st.columns(2)

with c1:
    # 1. Violation Distribution (Pie Chart)
    cat_counts = df_filtered["ViolationCategory"].value_counts().reset_index()
    cat_counts.columns = ["Category", "Count"]
    fig1 = px.pie(cat_counts, values='Count', names='Category', title="Violation Distribution")
    st.plotly_chart(fig1, use_container_width=True)

with c2:
    # 2. Violations by Day of Week (Bar Chart)
    day_counts = df_filtered["DayOfWeek"].value_counts().reset_index()
    day_counts.columns = ["Day", "Count"]
    order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    fig2 = px.bar(day_counts, x="Day", y="Count", title="Violations by Day", category_orders={"Day": order})
    st.plotly_chart(fig2, use_container_width=True)

# 3. Demographic Analysis: Violations by Race
st.subheader("Demographic Analysis: Violations by Race")
race_counts = df_filtered["Race"].value_counts().reset_index()
race_counts.columns = ["Race", "Count"]
fig3 = px.bar(race_counts, x="Count", y="Race", orientation='h', title="Violations by Race", color="Race")
st.plotly_chart(fig3, use_container_width=True)
