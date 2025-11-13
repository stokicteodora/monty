# #########################################################################################################################################
# Teodora Stokic
# 13.11.2025
# Monty-Hall-Problematik
# doesn't work and it isn't done
# ########################################################################################################################################

import random

print("1. Türe")
print("2. Türe")
print("3. Türe")

respond = int(input("Wähle eine Türe: "))

winner_door = [1, 2, 3]
random_winner_door = random.choice(winner_door)
print("Gewinner-Tür ist:", random_winner_door) # test

bad_door = [1, 2, 3]
bad_door.remove(respond)

if random_winner_door in bad_door:
    bad_door.remove(random_winner_door)

random_bad_door = random.choice(bad_door)
response2 = input(f"Hinter Tür {random_bad_door} befindet sich kein Preis. Willst du wechseln (ja) oder bleiben (bleiben)? ")
if response2 == "ja":
    remaining_door = [1, 2, 3]
    remaining_door.remove(respond)
    remaining_door.remove(random_bad_door)
    if remaining_door == random_winner_door:
        print ("Du hast gewonnen!")
    else:
        print ("Du hast verloren.")
elif (response2 == "bleiben" and respond == random_winner_door):
    print ("Du hast gewonnen.")
elif (response2 == "bleiben" and respond != random_winner_door):
    print ("Du hast verloren.")
