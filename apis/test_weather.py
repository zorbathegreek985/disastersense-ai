from apis.weather_api import get_weather

df, error = get_weather("Muzaffarpur")

print(df)
print("error:", error)
