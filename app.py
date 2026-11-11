"""
app.py
------
Streamlit dashboard for the Marvel Rivals Tier List Predictor.

Displays hero cards grouped by predicted tier (S/A/B/C/D), with each
hero's role and winrate. Reads the saved snapshot in data/hero_tiers.csv,
so it runs without the (now offline) Marvel Rivals API.

Run with: streamlit run app.py
"""

import streamlit as st
import pandas as pd

ROLE_COLORS = {
    "Vanguard": "#4c8bf5",
    "Duelist": "#e5484d",
    "Strategist": "#30a46c",
}


def load_data():
    """Load hero tier predictions from the data snapshot."""
    return pd.read_csv("data/hero_tiers.csv")


def hero_card(hero):
    """Return the HTML for one hero card."""
    color = ROLE_COLORS.get(hero["role"], "#888")
    return f"""
    <div style="border:1px solid {color}55; border-left:4px solid {color};
                border-radius:8px; padding:8px 10px; margin-bottom:8px;">
      <div style="font-weight:600; text-transform:capitalize;">{hero['hero_name']}</div>
      <div style="font-size:12px; color:{color};">{hero['role']}</div>
      <div style="font-size:12px; opacity:0.7;">{hero['winrate']:.1%} winrate</div>
    </div>
    """


def render_tier(data, tier, per_row=6):
    """Render a grid of hero cards for a given tier, best winrate first."""
    tier_heroes = data[data["tier"] == tier].sort_values("winrate", ascending=False)
    if tier_heroes.empty:
        return

    st.subheader(f"{tier} Tier · {len(tier_heroes)} heroes")
    rows = [tier_heroes.iloc[i:i + per_row] for i in range(0, len(tier_heroes), per_row)]
    for row in rows:
        cols = st.columns(per_row)
        for col, (_, hero) in zip(cols, row.iterrows()):
            col.markdown(hero_card(hero), unsafe_allow_html=True)


st.set_page_config(page_title="Marvel Rivals Tier List Predictor", layout="wide")
st.title("Marvel Rivals Tier List Predictor")
st.caption(
    "KMeans (k=5) on role-normalized stats, tiers ranked by cluster winrate. "
    "Data snapshot from June 2026; the community API has since gone offline."
)

data = load_data()

roles = st.multiselect("Roles", sorted(data["role"].unique()), default=sorted(data["role"].unique()))
filtered = data[data["role"].isin(roles)]

for tier in ["S", "A", "B", "C", "D"]:
    render_tier(filtered, tier)
