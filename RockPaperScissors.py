import random

Rock = ('''    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)''')

Paper = ('''    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)''')

Scissors = ('''    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)''')

game_images = [Rock, Paper, Scissors]

#Human version

human = int(input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors.\n"))

if human >= 0 and human <= 2:
    print(game_images[human])
    
#Computer version

    computer = random.randint(0,2) 
    print("\nComputer chose: ")
    print(game_images[computer])

#Conditions    

    if computer == human:
        print("It's a draw.")

    elif computer == 0 and human == 1:
        print("You Win!!")

    elif computer == 1 and human == 2:
        print("You Win!!")

    elif computer == 2 and human == 0:
        print("You Win!!")

    elif computer == 1 and human == 0:
        print("Computer Wins!")

    elif computer == 2 and human == 1:
        print("Computer Wins!")

    elif computer == 0 and human == 2:
        print("Computer Wins")

else:
    print("Typed wrong try again...")
