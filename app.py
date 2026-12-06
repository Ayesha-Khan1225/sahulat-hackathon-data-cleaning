import streamlit as st
import pandas as pd
import plotly.express as px
import seaborn as sns
import matplotlib.pyplot as plt

# Page Configuration
st.set_page_config(page_title="Sahulat Customer Analytics", layout="wide")

st.title("🚀 Sahulat Super App: Customer Data & Analytics Dashboard")
st.markdown("Interactive dashboard exploring cleaned customer demographics, areas, and language preferences.")

# Load Cleaned Data
@st.cache_data
def load_data():
    return pd.read_csv("cleaned_customers.csv")

df = load_data()

# Feature Engineering for Visuals (Account Age)
df['signup_date'] = pd.to_datetime(df['signup_date'])
reference_date = df['signup_date'].max()
df['account_age_days'] = (reference_date - df['signup_date']).dt.days

# Sidebar Filters
st.sidebar.header("Filter Controls")
selected_language = st.sidebar.selectbox("Select Preferred Language", ["All"] + sorted(df['preferred_language'].unique().tolist()))

# Filter DataFrame
filtered_df = df if selected_language == "All" else df[df['preferred_language'] == selected_language]

# KPI Metrics Row
col1, col2, col3 = st.columns(3)
col1.metric("Total Clean Customers", len(filtered_df))
col2.metric("Unique Areas Covered", filtered_df['area'].nunique())
col3.metric("Supported Languages", filtered_df['preferred_language'].nunique())

st.markdown("---")

# Row 1: Bar Chart & Histogram
col_a, col_b = st.columns(2)

with col_a:
    st.subheader("📊 Top Customer Areas")
    area_counts = filtered_df['area'].value_counts().reset_index()
    area_counts.columns = ['area', 'count']
    fig_bar = px.bar(area_counts.head(10), x='area', y='count', color='count', title="Top 10 Areas", template="plotly_white")
    st.plotly_chart(fig_bar, use_container_width=True)

with col_b:
    st.subheader("📈 Customer Account Age Distribution")
    fig_hist = px.histogram(filtered_df, x='account_age_days', nbins=20, title="Account Tenure (Days)", template="plotly_white", color_discrete_sequence=['#2E86C1'])
    st.plotly_chart(fig_hist, use_container_width=True)

# Row 2: Box Plot & Heatmap
col_c, col_d = st.columns(2)

with col_c:
    st.subheader("📦 Account Age Spread by Language")
    fig_box, ax_box = plt.subplots(figsize=(6, 4))
    sns.boxplot(data=filtered_df, x='preferred_language', y='account_age_days', palette='Set2', ax=ax_box)
    ax_box.set_title("Account Age vs Language")
    st.pyplot(fig_box)

with col_d:
    st.subheader("🔥 Area vs. Language Density Heatmap")
    top_areas = filtered_df['area'].value_counts().head(6).index
    heatmap_data = pd.crosstab(filtered_df[filtered_df['area'].isin(top_areas)]['area'], filtered_df['preferred_language'])
    fig_heat, ax_heat = plt.subplots(figsize=(6, 4))
    sns.heatmap(heatmap_data, annot=True, fmt='d', cmap='YlGnBu', ax=ax_heat)
    ax_heat.set_title("Top Areas vs Language")
    st.pyplot(fig_heat)

# Raw Data Table Preview
st.markdown("---")
st.subheader("🗂️ Cleaned Customer Records Explorer")
if st.checkbox("Show Raw Data Table"):
    st.dataframe(filtered_df)