import streamlit as st
import pandas as pd
import plotly.express as px

from sqlalchemy import create_engine
from dotenv import load_dotenv

import os


# ======================================
# CONFIG
# ======================================

st.set_page_config(
    page_title="Blockchain Energy Credit Dashboard",
    layout="wide"
)

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL)


# ======================================
# LOAD DATA
# ======================================

generation_df = pd.read_sql(
    "SELECT * FROM energy_generation",
    engine
)

token_df = pd.read_sql(
    "SELECT * FROM energy_tokens",
    engine
)

producer_df = pd.read_sql(
    "SELECT * FROM producers",
    engine
)


# ======================================
# DATA PROCESSING
# ======================================

generation_df["generation_timestamp"] = pd.to_datetime(
    generation_df["generation_timestamp"]
)

generation_df["date"] = generation_df[
    "generation_timestamp"
].dt.date


daily_generation = (
    generation_df
    .groupby("date")["energy_generated_kwh"]
    .sum()
    .reset_index()
)

daily_carbon = (
    generation_df
    .groupby("date")["carbon_offset_kg"]
    .sum()
    .reset_index()
)


top_producers = (
    generation_df
    .groupby("producer_id")["energy_generated_kwh"]
    .sum()
    .reset_index()
    .sort_values(
        by="energy_generated_kwh",
        ascending=False
    )
    .head(5)
)


token_status = (
    token_df["status"]
    .value_counts()
    .reset_index()
)

token_status.columns = [
    "status",
    "count"
]


# ======================================
# SIDEBAR
# ======================================

st.sidebar.title("⚙ Dashboard Controls")

selected_sources = st.sidebar.multiselect(
    "Energy Sources",
    producer_df["energy_source"].unique(),
    default=producer_df["energy_source"].unique()
)

show_raw_data = st.sidebar.checkbox(
    "Show Raw Data Tables",
    value=False
)


# ======================================
# FILTER DATA
# ======================================

filtered_producers = producer_df[
    producer_df["energy_source"].isin(selected_sources)
]


# ======================================
# HEADER
# ======================================

st.title("⚡ Blockchain Energy Credit Platform")

st.caption(
    "Renewable Energy Tokenization & Sustainability Analytics"
)

st.divider()


# ======================================
# KPI SECTION
# ======================================

total_energy = generation_df[
    "energy_generated_kwh"
].sum()

total_offset = generation_df[
    "carbon_offset_kg"
].sum()

total_tokens = token_df[
    "token_amount"
].sum()

retired_tokens = (
    token_df["status"] == "retired"
).sum()


col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Renewable Energy",
    f"{total_energy:,.0f} kWh"
)

col2.metric(
    "Carbon Offset",
    f"{total_offset:,.0f} kg CO₂"
)

col3.metric(
    "Tokens Minted",
    f"{total_tokens:,.0f}"
)

col4.metric(
    "Retired Tokens",
    retired_tokens
)


st.divider()


# ======================================
# ENERGY TREND
# ======================================

st.subheader("📈 Renewable Energy Trend")

energy_chart = px.area(
    daily_generation,
    x="date",
    y="energy_generated_kwh",
    title="Daily Renewable Energy Generation"
)

st.plotly_chart(
    energy_chart,
    use_container_width=True
)


# ======================================
# CARBON OFFSET TREND
# ======================================

st.subheader("🌱 Carbon Offset Trend")

carbon_chart = px.line(
    daily_carbon,
    x="date",
    y="carbon_offset_kg",
    markers=True,
    title="Daily Carbon Offset"
)

st.plotly_chart(
    carbon_chart,
    use_container_width=True
)


# ======================================
# LOWER SECTION
# ======================================

left_col, right_col = st.columns(2)


with left_col:

    st.subheader("⚡ Renewable Energy Mix")

    source_chart = px.pie(
        producer_df,
        names="energy_source",
        hole=0.5,
        title="Energy Source Distribution"
    )

    st.plotly_chart(
        source_chart,
        use_container_width=True
    )


with right_col:

    st.subheader("🪙 Token Lifecycle")

    token_chart = px.pie(
        token_status,
        names="status",
        values="count",
        hole=0.5,
        title="Token Status Distribution"
    )

    st.plotly_chart(
        token_chart,
        use_container_width=True
    )


# ======================================
# PRODUCER LEADERBOARD
# ======================================

st.subheader("🏆 Top Renewable Producers")

leaderboard_chart = px.bar(
    top_producers,
    x="producer_id",
    y="energy_generated_kwh",
    title="Top Producers by Energy Generation"
)

st.plotly_chart(
    leaderboard_chart,
    use_container_width=True
)


# ======================================
# RAW DATA
# ======================================

if show_raw_data:

    st.divider()

    st.subheader("Raw Platform Data")

    with st.expander("Energy Generation Data"):
        st.dataframe(
            generation_df,
            use_container_width=True
        )

    with st.expander("Token Data"):
        st.dataframe(
            token_df,
            use_container_width=True
        )

    with st.expander("Producer Data"):
        st.dataframe(
            producer_df,
            use_container_width=True
        )