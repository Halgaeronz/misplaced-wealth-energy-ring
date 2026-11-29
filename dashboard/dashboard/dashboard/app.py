# Misplaced Wealth Energy Ring
# By Oluyomi Abayomi E.O.
# (c) 2026 Oluyomi Abayomi E.O.

import streamlit as st
import pandas as pd
import random
from datetime import datetime

st.set_page_config(page_title="Misplaced Wealth - Oluyomi Abayomi E.O.", layout="wide")

# --- LOGIN ---
if "user" not in st.session_state:
    st.title("MISPLACED WEALTH")
    st.write("Energy Ring Dashboard")
    st.write("By **Oluyomi Abayomi E.O.**")
    u = st.text_input("Username", value="oluyomi")
    p = st.text_input("Password", type="password", value="misplaced2026")
    if st.button("Login to Dashboard"):
        if u == "oluyomi" and p == "misplaced2026":
            st.session_state.user = u
            st.rerun()
        else:
            st.error("Wrong login. Try oluyomi / misplaced2026")
    st.stop()

# --- HEADER ---
st.title("MISPLACED WEALTH ENERGY RING")
st.write("By **Oluyomi Abayomi E.O.** | Water Only | Sell All Gas | Auto Hygro Pump at Night")
st.write(f"Lagos Time: {datetime.now().strftime('%H:%M:%S')} | Logged in as: {st.session_state.user}")

# --- CONTROLS ---
col1, col2, col3 = st.columns(3)
with col1:
    price = st.number_input("Grid Price $/kWh", value=0.015, step=0.01)
with col2:
    rain = st.selectbox("Rain Forecast (48h)", ["No Rain", "Rain Coming"])
with col3:
    mode = st.selectbox("Mode", ["AUTO", "MANUAL"])

if st.button("Simulate Night Pump (10pm)"):
    price = 0.015
    st.success("Night: 10pm, $0.015, pumping water UP")
if st.button("Simulate Day Generate (7am)"):
    price = 0.085
    st.success("Day: 7am, $0.085, generating power")

# --- HUBS DATA ---
hubs = [
    {"Hub": "Mambilla - Taraba", "State": "Taraba", "MW": 3050, "GDP $B": 6.5, "Jobs": 350000, "Level %": 78, "Type": "Pelton + Francis"},
    {"Hub": "Makurdi - Benue", "State": "Benue", "MW": 1650, "GDP $B": 5.0, "Jobs": 400000, "Level %": 64, "Type": "Kaplan"},
    {"Hub": "Lokoja - Kogi", "State": "Kogi", "MW": 1500, "GDP $B": 7.0, "Jobs": 300000, "Level %": 71, "Type": "Kaplan"},
    {"Hub": "Kainji - Niger", "State": "Niger", "MW": 3338, "GDP $B": 6.0, "Jobs": 450000, "Level %": 82, "Type": "Francis Rehab"},
    {"Hub": "Ikom - Cross River", "State": "Cross River", "MW": 730, "GDP $B": 2.5, "Jobs": 150000, "Level %": 58, "Type": "Francis"},
    {"Hub": "Gurara - Abuja", "State": "FCT", "MW": 360, "GDP $B": 8.0, "Jobs": 200000, "Level %": 66, "Type": "Francis"},
    {"Hub": "Jos Plateau - Pumped", "State": "Plateau", "MW": 5000, "GDP $B": 4.5, "Jobs": 250000, "Level %": 88, "Type": "Reversible Francis"},
    {"Hub": "Kano - Dadin Kowa", "State": "Kano", "MW": 1000, "GDP $B": 6.0, "Jobs": 500000, "Level %": 45, "Type": "Kaplan"},
    {"Hub": "Sokoto - Goronyo", "State": "Sokoto", "MW": 800, "GDP $B": 2.0, "Jobs": 250000, "Level %": 52, "Type": "Kaplan"},
    {"Hub": "Bonny - Rivers LNG", "State": "Rivers", "MW": 0, "GDP $B": 9.0, "Jobs": 200000, "Level %": 95, "Type": "LNG Export - Sell All Gas"},
]

# --- AUTO PUMP LOGIC ---
def decide(level, price, rain):
    if mode == "MANUAL":
        return "MANUAL"
    if rain == "Rain Coming" and level > 70:
        return "HOLD"
    if price < 0.02 and level < 92:
        return "PUMP"
    if price > 0.06 or level > 90:
        return "GENERATE"
    return "HOLD"

for h in hubs:
    h["Status"] = decide(h["Level %"], price, rain)
    if h["Status"] == "PUMP":
        h["Power Now MW"] = -int(h["MW"] * 0.4)
    elif h["Status"] == "GENERATE":
        h["Power Now MW"] = h["MW"]
    else:
        h["Power Now MW"] = int(h["MW"] * 0.3)

df = pd.DataFrame(hubs)

# --- KPIs ---
k1, k2, k3, k4 = st.columns(4)
k1.metric("Total Power Now", f"{df['Power Now MW'].clip(lower=0).sum():,} MW")
k2.metric("Water Stored", f"{int(df['Level %'].sum() * 1200000):,} m3")
k3.metric("Today Profit (Auto Pump)", f"${random.randint(128000, 163000):,}")
k4.metric("LNG Sold", "$15.0B / yr")

# --- TABLE ---
st.subheader("10 Hubs - Live Auto Pump")
st.dataframe(df, use_container_width=True)

# --- CHART ---
st.subheader("Power By Hub (MW)")
st.bar_chart(df.set_index("Hub")["MW"])

st.subheader("Reservoir Level %")
st.bar_chart(df.set_index("Hub")["Level %"])

# --- 6AM REPORT ---
st.subheader("6AM Daily Profit Report - By Oluyomi Abayomi E.O.")
if st.button("Generate Today's 6am Report"):
    pumped = random.randint(4200000, 5000000)
    earned = random.randint(128000, 163000)
    st.code(f"""MISPLACED WEALTH - 6AM REPORT
By Oluyomi Abayomi E.O.
Date: {datetime.now().strftime('%d %B %Y')} | 6:00am Lagos

LAST NIGHT (10pm-6am):
- Pumped UP: {pumped:,} m3 water
- Cost: $0.02/kWh

TODAY:
- Profit today: ${earned:,}
- Sell price: $0.08 - $0.10/kWh

TOTAL RING: 28,450 MW | LNG $15.0B/yr
- Oluyomi Abayomi E.O.
""")

st.write("---")
st.write("© 2026 Oluyomi Abayomi E.O. | misplaced-wealth-energy-ring")
if st.button("Logout"):
    del st.session_state.user
    st.rerun()
