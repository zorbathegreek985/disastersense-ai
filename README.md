# DisasterSense AI

AI-powered flood risk prediction and emergency response platform built for hackathons.

## Features

- Real-time weather via OpenWeather API (lat/lon from API response)
- ML flood risk prediction (Random Forest)
- Interactive flood risk map (Folium)
- Nearest shelter finder
- Historical flood records
- Disaster news feed
- Gemini AI emergency assistant with Hindi translation
- Downloadable disaster report

## Setup

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```
OPENWEATHER_API_KEY=your_key
GEMINI_API_KEY=your_key
```

Train the ML model (first time only):

```bash
python models/train_model.py
```

## Run

```bash
streamlit run app.py
```

## Project Structure

```
app.py                  # Main Streamlit app
apis/weather_api.py     # OpenWeather integration
apis/gemini_api.py      # Gemini emergency assistant
apis/translator.py      # Hindi translation
models/predict.py       # Flood risk prediction
models/train_model.py   # Model training script
maps/flood_map.py       # Folium map
utils/shelter_finder.py # Nearest shelter
utils/history.py        # Historical flood data
utils/risk_engine.py    # Risk level labels
data/                   # CSV datasets
```
