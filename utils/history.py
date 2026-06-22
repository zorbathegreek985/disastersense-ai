import os

import pandas as pd

HISTORY_PATH = os.path.join(
    os.path.dirname(__file__), "..", "data", "historical_floods.csv"
)


def get_history() -> pd.DataFrame:
    """Load historical flood records from CSV."""
    if not os.path.exists(HISTORY_PATH):
        raise FileNotFoundError(HISTORY_PATH)
    return pd.read_csv(HISTORY_PATH)
