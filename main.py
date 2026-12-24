print(r'''*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\` . "-._ /_______________|_______
|                   | |o;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/[TomekK]
*******************************************************************************''')
print("Welcome to the Treasure Island")
direction=input("Choose your faith ; enter 'l' for left or 'r' for right: ").lower()
if direction=='r':
    print("Game over you fell into a giant pit")

elif direction =='l':
    s_w=input("Type 's' to swim and escape or type 'w' to wait for a boat: ").lower()
    if s_w=='s':
        print("Game over! you were eaten by a giant shark")
    elif s_w=='w':
        color=input("Enter 'b' if you wanna enter the blue door, enter 'r' if you wanna enter the red door or enter 'y' if you wanna enter the yellow door...")
        if color=='b':
            print("Game over you were eaten by a devil!")
        elif color=='r':
            print("Game Over! you were cooked in hot oil.")
        elif color=='y':
            print("CONGRATULATIONS YOU FOUND THE TREASURE!!!!!! ")
        else:
            print("invalid input")

    else:
        print("wrong input")

else:
    print("wrong input")
