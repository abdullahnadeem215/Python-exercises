import random

print("----------Welcome! To the Guess Game---------------")

minimum = int(input("Enter the minimum number to get started: "))
maximum = int(input("Enter the maximum number to get started: "))

ch=7
turn = 0

random = random.randint(minimum, maximum)
guess = int(input("Enter your guess: "))
while(turn<=ch):
  turn = turn+1
  if(guess == random):
    Print(f"You Got it! in your {random} turn.")
    break
  if(guess != random and turn==ch):
    print("Better Luck! next time.The number was ",random,".")
    break
  elif(guess<random):
    guess  = int(input("Your guess is too low.Please try a higher number."))
    continue
  elif(guess>random):
    guess = int(input("Your guess is too high.Please try a lower number."))
    continue
