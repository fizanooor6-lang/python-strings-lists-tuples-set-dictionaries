#task22
cricket = {"Ali",
"Sara", "Hamza", "Usman"}
hockey = {"Usman", "Bilal", "Sara"}
both_games = list(cricket.intersection(hockey))
both_games.sort()
only_one_game = list(cricket.symmetric_difference(hockey)) 
only_one_game.sort()
print(both_games)
print(only_one_game)