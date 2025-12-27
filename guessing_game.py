import random
comp = random.randint(1, 20)
while True:
  user = int(input("guess a number between 1 to 20"))
  if comp == user :
    print(" you won ")
    break 
  else:
    print(" try again")
    
    
