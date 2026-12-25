#task21
cricket = {"Ali",
"Sara", "Hamza", "Usman"}
hockey = {"Usman", "Bilal", "Sara"}
print(len(cricket.union(hockey)))
print(len(cricket.intersection(hockey)))
print(len(cricket.difference(hockey)))
print(len(hockey.difference(cricket)))
print(len(cricket.symmetric_difference(hockey)))
