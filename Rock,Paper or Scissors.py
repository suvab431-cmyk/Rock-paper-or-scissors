import random
emoji = {'r':'🪨','p':'📃','s':'✂️'}
mylist = ("r", "p", "s")
while True:
    user_choice = input('Rock,Paper, o scissors?(r/p/s): ').lower()
    if user_choice not in mylist:
        print('Invalid choice 🤦‍♂️')
        continue
    computer_choice = random.choice(mylist)
    if (user_choice == 'r' and computer_choice == 's') or \
   (user_choice == 'p' and computer_choice == 'r') or \
   (user_choice == 's' and computer_choice == 'p'):
        print("You win")
        break
    elif user_choice == computer_choice:
        print("Tie")
    
    elif  (user_choice == 'r' and computer_choice == 'p') or \
   (user_choice == 'p' and computer_choice == 's') or \
   (user_choice == 's' and computer_choice == 'r'):
        print("You lose")
    
    print(f'You chose {emoji[user_choice]}')
    print(f'Computer chose {emoji[computer_choice]}')
    should_continue = input('Continue?(y/n): ').lower()
    # how_many_time = input('How many time you want play the game?: ').lower()
    if should_continue == 'n':
        break
    