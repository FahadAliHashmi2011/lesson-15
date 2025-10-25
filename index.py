import random
playing= True
number=str(random.randint(10,20))
print("i will randomly generate a number from 0 to 9 and you have to guess each digit one by one")
print("the game ends when you get one hero")
while playing :
  guess =input("give me your best guess \n")
  if number == guess:
    print("you win the game")
    print("the number was",number)
    break
  else:
    print("your guess wasnt quite right. \n")