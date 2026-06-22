import math
import os

import pandas as pd

SHELTERS_PATH = os.path.join(
    os.path.dirname(__file__), "..", "data", "shelters.csv"
)


def calculate_distance(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Approximate distance in km using Euclidean projection."""
    return math.sqrt((lat1 - lat2) ** 2 + (lon1 - lon2) ** 2) * 111


def find_nearest_shelter(user_lat: float, user_lon: float):
    """Return the nearest shelter and its distance in km."""
    if not os.path.exists(SHELTERS_PATH):
        raise FileNotFoundError(SHELTERS_PATH)

    shelters = pd.read_csv(SHELTERS_PATH)
    if shelters.empty:
        raise ValueError("No shelters found in data file.")

    nearest = None
    min_distance = float("inf")

    for _, shelter in shelters.iterrows():
        distance = calculate_distance(
            user_lat, user_lon,
            shelter["latitude"], shelter["longitude"],
        )
        if distance < min_distance:
            min_distance = distance
            nearest = shelter

    return nearest, round(min_distance, 2)
