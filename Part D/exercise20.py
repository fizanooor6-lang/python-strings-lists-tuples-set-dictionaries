#task20
cities = {"Lahore", "Multan", "Quetta"}

cities.remove("Multan")
cities.discard("Karachi")

print(len(cities))
print("Multan" in cities)

# remove Karachi will give a Error because Karachi is not present.