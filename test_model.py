from models.predict import predict_risk

score = predict_risk(
    rainfall=85,
    humidity=90,
    terrain_risk=8,
    flood_frequency=6
)

print("Risk Score:", score)