import random


def whoWins(comp, player):
    if(comp==player):
        return None
    elif(comp== "s"):
        if(player == "w"):
            return False
        else:
            return True
    elif(comp == "w"):
        if(player == "s"):
            return True
        else:
            return False
    elif(comp == "g"):
        if player == "s":
            return False
        else:
            return True


radNum = random.randint(1,3)

if(radNum == 1):
    comp = "w"
elif(radNum == 2):
    comp = "w"
elif(radNum == 3):
    comp = "g"

player = input("choose s(snake), w(water) or g(gun)")    
print("computer choose : ", comp)

a = whoWins(comp, player)
if(a== None):
    print("The game is a tie")
elif(a):
    print("You Win!")
else:
    print("You lose ..")