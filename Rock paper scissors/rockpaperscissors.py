import random
rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
game_play = [rock,paper,scissors]
print("LETS PLAY ROCK PAPER SCISSORS!!!!!!")
print("YOUR MOVE")
your_choice = int(input("What do you choose? type 0 for rock, 1 for paper and 2 for scissors: "))
if your_choice>=0 and your_choice<=2:
    print(game_play[your_choice])
comp_choice = random.randint(0,2)

print(f"COMPUTER'S MOVE: {comp_choice}")
print(game_play[comp_choice])
if your_choice==comp_choice:
    print("ITS A DRAW")
elif comp_choice>your_choice:
    print("YOU LOSE")
elif your_choice==0 and comp_choice==2:
    print("YOU WIN!!")
elif your_choice==2 and comp_choice==0:
    print("YOU LOSE")
elif 0 < your_choice > 2:
    print("INVALID CHOICE! YOU LOSE")
else:
    print("YOU WIN!!!")
