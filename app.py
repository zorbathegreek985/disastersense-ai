import streamlit as st

from utils.env_config import debug_env_status, load_project_env

load_project_env()
debug_env_status()

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from streamlit_folium import st_folium

from apis.gemini_api import emergency_chat
from apis.translator import translate_to_hindi
from apis.weather_api import get_weather
from maps.flood_map import create_map
from models.predict import predict_risk
from utils.history import get_history
from utils.risk_engine import get_risk_level
from utils.shelter_finder import find_nearest_shelter

st.set_page_config(
    page_title="DisasterSense AI",
    page_icon="🌊",
    layout="wide",
)

st.markdown(
    """
    <style>
    .main-header {
        background: linear-gradient(90deg, #0f4c75 0%, #3282b8 50%, #bbe1fa 100%);
        padding: 1.5rem 2rem;
        border-radius: 12px;
        color: white;
        margin-bottom: 1.5rem;
    }
    .main-header h1 { margin: 0; font-size: 2.2rem; }
    .main-header p { margin: 0.4rem 0 0; opacity: 0.95; }
    .metric-card {
        background: #f8fafc;
        border: 1px solid #e2e8f0;
        border-radius: 10px;
        padding: 1rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="main-header">
        <h1>🌊 DisasterSense AI</h1>
        <p><b>Predict • Prepare • Protect</b> — AI-powered disaster prediction and emergency response</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.sidebar.title("🌊 DisasterSense AI")
st.sidebar.info(
    "Enter a city to analyze flood risk, find shelters, "
    "and get AI-powered emergency guidance."
)

if "analyze_clicked" not in st.session_state:
    st.session_state.analyze_clicked = False

language = st.sidebar.selectbox(
    "Language",
    ["English", "Hindi"],
    key="language_select",
)

city = st.sidebar.text_input(
    "Enter City",
    value="Muzaffarpur",
    key="city_input",
)

if st.sidebar.button("🔍 Analyze", key="analyze_btn", use_container_width=True):
    st.session_state.analyze_clicked = True

if not st.session_state.analyze_clicked:
    st.info("👈 Enter a city and click **Analyze** to begin.")
else:
    with st.spinner(f"Fetching weather data for {city}..."):
        
        result = get_weather(city)

    weather_df, weather_error = result

    if weather_df is None or weather_df.empty:
        st.error(
            weather_error
            or (
                "Weather API failed. Check your city name and "
                "ensure OPENWEATHER_API_KEY is set in .env"
            )
        )
        st.stop()

    required_cols = [
        "temperature", "humidity", "rainfall",
        "wind_speed", "latitude", "longitude",
    ]
    missing = [c for c in required_cols if c not in weather_df.columns]
    if missing:
        st.error(f"Weather data is incomplete. Missing: {', '.join(missing)}")
        st.stop()

    temp = float(weather_df["temperature"].iloc[0])
    humidity = float(weather_df["humidity"].iloc[0])
    rainfall = float(weather_df["rainfall"].iloc[0])
    wind = float(weather_df["wind_speed"].iloc[0])
    lat = float(weather_df["latitude"].iloc[0])
    lon = float(weather_df["longitude"].iloc[0])

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("🌡 Temperature", f"{temp:.1f} °C")
    col2.metric("💧 Humidity", f"{humidity:.0f}%")
    col3.metric("☁ Rainfall", f"{rainfall:.1f} mm")
    col4.metric("💨 Wind Speed", f"{wind:.1f} m/s")

    try:
        score = predict_risk(
            rainfall=rainfall,
            humidity=humidity,
            terrain_risk=50,
            flood_frequency=5,
        )
    except FileNotFoundError:
        st.error(
            "ML model not found. Run `python models/train_model.py` to generate "
            "`models/flood_model.pkl`."
        )
        st.stop()
    except Exception as exc:
        st.error(f"Prediction failed: {exc}")
        st.stop()

    risk_level = get_risk_level(score)

    left, right = st.columns([1, 1])

    with left:
        st.subheader(f"🌊 Flood Risk: {score:.1f}%")
        st.metric("Risk Level", risk_level)

        if score >= 80:
            st.error("🚨 CRITICAL FLOOD ALERT — Evacuate if advised.")
        elif score >= 60:
            st.warning("⚠ HIGH FLOOD RISK — Prepare for evacuation.")
        elif score >= 30:
            st.info("🟡 MODERATE FLOOD RISK — Stay alert.")
        else:
            st.success("🟢 LOW FLOOD RISK — Conditions are stable.")

        gauge = go.Figure(
            go.Indicator(
                mode="gauge+number",
                value=score,
                title={"text": "Flood Risk Score"},
                gauge={
                    "axis": {"range": [0, 100]},
                    "bar": {"color": "#1e3a5f"},
                    "steps": [
                        {"range": [0, 30], "color": "#86efac"},
                        {"range": [30, 60], "color": "#fde047"},
                        {"range": [60, 80], "color": "#fb923c"},
                        {"range": [80, 100], "color": "#ef4444"},
                    ],
                },
            )
        )
        gauge.update_layout(height=280, margin=dict(t=50, b=20, l=30, r=30))
        st.plotly_chart(gauge, use_container_width=True, key="risk_gauge")

    with right:
        st.subheader("🧠 AI Recommendations")
        if score < 30:
            st.success(
                "✅ Monitor weather updates\n\n"
                "✅ Stay informed via local news\n\n"
                "✅ Keep emergency contacts ready"
            )
        elif score < 60:
            st.warning(
                "⚠ Prepare an emergency kit\n\n"
                "⚠ Charge all devices\n\n"
                "⚠ Monitor government alerts"
            )
        else:
            st.error(
                "🚨 Prepare for evacuation\n\n"
                "🚨 Move valuables to higher ground\n\n"
                "🚨 Follow government advisories immediately"
            )

        st.subheader("📈 Risk Trend (Simulated)")
        trend_df = pd.DataFrame({
            "Hour": ["6 AM", "9 AM", "12 PM", "3 PM", "6 PM", "9 PM"],
            "Risk": [
                max(score - 20, 0),
                max(score - 15, 0),
                max(score - 10, 0),
                max(score - 5, 0),
                score,
                min(score + 5, 100),
            ],
        })
        trend_fig = px.line(
            trend_df, x="Hour", y="Risk", markers=True,
            color_discrete_sequence=["#3282b8"],
        )
        trend_fig.update_layout(
            height=280,
            yaxis_range=[0, 100],
            margin=dict(t=20, b=20, l=20, r=20),
        )
        st.plotly_chart(trend_fig, use_container_width=True, key="risk_trend")

    map_col, shelter_col = st.columns([2, 1])

    with map_col:
        st.subheader("🗺 Flood Risk Map")
        try:
            risk_map = create_map(lat, lon)
            st_folium(risk_map, width=None, height=450, key="flood_map")
        except Exception as exc:
            st.warning(f"Could not render map: {exc}")

    with shelter_col:
        st.subheader("🏠 Nearest Shelter")
        try:
            shelter, distance = find_nearest_shelter(lat, lon)
            st.success(
                f"**{shelter['name']}**\n\n"
                f"📍 {shelter['address']}\n\n"
                f"🚶 {distance} km away"
            )
        except FileNotFoundError:
            st.error("Shelter data not found (`data/shelters.csv`).")
            shelter, distance = {"name": "N/A", "address": "N/A"}, 0.0
        except Exception as exc:
            st.error(f"Could not find shelter: {exc}")
            shelter, distance = {"name": "N/A", "address": "N/A"}, 0.0

        st.subheader("📞 Emergency Contacts")
        st.info(
            "**NDMA Helpline:** 1078\n\n"
            "**Police:** 100\n\n"
            "**Ambulance:** 108\n\n"
            "**Fire Brigade:** 101"
        )

    hist_col, news_col = st.columns(2)

    with hist_col:
        st.subheader("📊 Historical Flood Records")
        try:
            history_df = get_history()
            st.dataframe(history_df, use_container_width=True, hide_index=True)
        except FileNotFoundError:
            st.warning("Historical data not found (`data/historical_floods.csv`).")
        except Exception as exc:
            st.warning(f"Could not load history: {exc}")

    with news_col:
        st.subheader("📰 Disaster Updates")
        try:
            news_df = pd.read_csv("data/news.csv")
            for item in news_df["title"]:
                st.markdown(f"• {item}")
        except FileNotFoundError:
            st.warning("News data not found (`data/news.csv`).")
        except Exception as exc:
            st.warning(f"Could not load news: {exc}")

    st.subheader("🤖 Emergency Assistant")
    question = st.text_input(
        "Ask a disaster preparedness question",
        placeholder="What should I do during a flash flood?",
        key="gemini_question",
    )

    if st.button("Get AI Advice", key="gemini_btn"):
        if not question.strip():
            st.warning("Please enter a question first.")
        else:
            with st.spinner("Consulting AI assistant..."):
                answer = emergency_chat(question)
            if answer:
                if language == "Hindi":
                    with st.spinner("Translating to Hindi..."):
                        answer = translate_to_hindi(answer)
                st.markdown(answer)
            else:
                st.error(
                    "AI assistant unavailable. Check GEMINI_API_KEY in .env"
                )

    report_text = f"""DisasterSense AI Report
========================

City: {city}
Coordinates: {lat:.4f}, {lon:.4f}

Weather
-------
Temperature: {temp:.1f} °C
Humidity: {humidity:.0f}%
Rainfall: {rainfall:.1f} mm
Wind Speed: {wind:.1f} m/s

Flood Assessment
----------------
Risk Score: {score:.1f}%
Risk Level: {risk_level}

Nearest Shelter
---------------
Name: {shelter['name']}
Address: {shelter['address']}
Distance: {distance} km

Emergency Contacts
----------------
NDMA: 1078 | Police: 100 | Ambulance: 108 | Fire: 101
"""

    st.download_button(
        label="📄 Download Report",
        data=report_text,
        file_name=f"disaster_report_{city.lower().replace(' ', '_')}.txt",
        mime="text/plain",
        key="download_report",
        use_container_width=True,
    )

st.sidebar.markdown("---")
st.sidebar.caption(
    "Built with Streamlit • ML • Gemini AI • OpenWeather • Folium"
)
