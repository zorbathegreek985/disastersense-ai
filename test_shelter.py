from utils.shelter_finder import find_nearest_shelter

shelter, distance = find_nearest_shelter(
    26.1209,
    85.3647
)

print("Nearest Shelter:")
print(shelter["name"])
print("Distance:", distance, "km")
print("Address:", shelter["address"])