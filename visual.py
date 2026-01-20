import streamlit as st
import pandas as pd
import plotly.express as px

# 1. Page Config
st.set_page_config(layout="wide", page_title="GII Dashboard")

# 2. Load Data (Using relative path for GitHub)
@st.cache_data
def load_data():
    df = pd.read_csv('GII_2011_2024_wide_format.tsv', sep='\t')
    score_cols = [col for col in df.columns if 'Score' in col]
    df_long = df.melt(id_vars=['Country'], value_vars=score_cols, var_name='Year_Raw', value_name='Score')
    df_long['Year'] = df_long['Year_Raw'].str.extract(r'(\d+)').astype(int)
    df_long = df_long[df_long['Score'] != -1]
    return df, df_long

df_wide, df_long = load_data()

# 3. Sidebar Interaction (Brushing & Linking)
st.sidebar.header("Global Filters")
sel_year = st.sidebar.slider("Select Year", 2011, 2024, 2024)
sel_country = st.sidebar.selectbox("Select Country", df_wide['Country'].unique())

# 4. The 4 Visualizations (Layout)
col1, col2 = st.columns(2)

with col1:
    # Viz 1: Map
    year_df = df_long[df_long['Year'] == sel_year]
    fig1 = px.choropleth(year_df, locations="Country", locationmode='ISO-3', color="Score", title=f"Innovation Map {sel_year}")
    st.plotly_chart(fig1, use_container_width=True)
    
    # Viz 2: Top 10
    fig2 = px.bar(year_df.nlargest(10, 'Score'), x='Score', y='Country', orientation='h', title="Top 10 Performers")
    st.plotly_chart(fig2, use_container_width=True)

with col2:
    # Viz 3: Trend (Linked to Country Selection)
    country_df = df_long[df_long['Country'] == sel_country]
    fig3 = px.line(country_df, x='Year', y='Score', title=f"Trend: {sel_country}")
    st.plotly_chart(fig3, use_container_width=True)

    # Viz 4: Distribution
    fig4 = px.box(year_df, y="Score", title="Global Score Distribution")
    st.plotly_chart(fig4, use_container_width=True)