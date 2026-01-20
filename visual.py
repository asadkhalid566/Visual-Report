import streamlit as st
import plotly.express as px
import pandas as pd

# Dashboard Setup
st.set_page_config(layout="wide", page_title="GII Report 2024")

# Load Data
df_wide = pd.read_csv('C:/Users/lenovo/Music/visual-datascience/Report&Model/GII_2011_2024_wide_format.tsv', sep='\t')

# Preprocessing Long Format
score_cols = [col for col in df_wide.columns if 'Score' in col]
df_long = df_wide.melt(id_vars=['Country'], value_vars=score_cols, var_name='Year_Raw', value_name='Score')
df_long['Year'] = df_long['Year_Raw'].str.extract(r'(\d+)').astype(int)
df_long = df_long[df_long['Score'] != -1]

st.title("Interactive Innovation Report")

# --- INTERACTION: SIDEBAR ---
with st.sidebar:
    st.header("Global Controls")
    sel_year = st.slider("Select Year", 2011, 2024, 2024)
    
    # BRUSHING & LINKING: The selection here updates the Trend and Comparison charts
    sel_country = st.selectbox("Highlight Country", df_wide['Country'].unique())

# --- LAYOUT: 4 VISUALIZATIONS ---
row1_col1, row1_col2 = st.columns(2)
row2_col1, row2_col2 = st.columns(2)

# Global Snapshot (Map)
with row1_col1:
    year_df = df_long[df_long['Year'] == sel_year]
    fig_map = px.choropleth(year_df, locations="Country", locationmode='ISO-3', 
                            color="Score", title=f"Global Scores ({sel_year})")
    st.plotly_chart(fig_map, width='stretch')

# Top 10 Comparison
with row1_col2:
    top_10 = year_df.nlargest(10, 'Score')
    fig_bar = px.bar(top_10, x='Score', y='Country', orientation='h', title="Top 10 Performers")
    st.plotly_chart(fig_bar, width='stretch')

# BRUSHING & LINKING RESULT: Country Trend
with row2_col1:
    country_df = df_long[df_long['Country'] == sel_country]
    fig_trend = px.line(country_df, x='Year', y='Score', title=f"Historical Trend: {sel_country}", markers=True)
    st.plotly_chart(fig_trend, width='stretch')

# BRUSHING & LINKING RESULT: Country vs. Global Distribution
with row2_col2:
    fig_dist = px.box(year_df, y="Score", title=f"Global Distribution vs. {sel_country}")
    # Link: Add a scatter point for the specific country on top of the distribution
    sel_score = year_df[year_df['Country'] == sel_country]['Score'].values[0]
    fig_dist.add_scatter(y=[sel_score], x=["Score"], name=sel_country, marker=dict(color='red', size=12))
    st.plotly_chart(fig_dist, width='stretch')