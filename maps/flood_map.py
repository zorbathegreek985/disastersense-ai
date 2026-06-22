import folium


def create_map(lat: float, lon: float) -> folium.Map:
    """Create an interactive flood risk map centered on the given coordinates."""
    m = folium.Map(location=[lat, lon], zoom_start=12)

    folium.Marker(
        [lat, lon],
        popup="Selected City",
        tooltip="Your Location",
        icon=folium.Icon(color="blue", icon="info-sign"),
    ).add_to(m)

    folium.Circle(
        location=[lat, lon],
        radius=3000,
        color="red",
        fill=True,
        fill_opacity=0.25,
        popup="Flood Risk Zone (3 km)",
    ).add_to(m)

    folium.Marker(
        [lat + 0.01, lon + 0.01],
        popup="Emergency Shelter",
        icon=folium.Icon(color="green", icon="home"),
    ).add_to(m)

    folium.Marker(
        [lat - 0.01, lon - 0.01],
        popup="Hospital",
        icon=folium.Icon(color="red", icon="plus"),
    ).add_to(m)

    return m
