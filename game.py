import random
s = random.randint(1,10)
n = int(input("Guess: "))
c = 1
i = 1

while n!=s and i<= 3:
    if(n>s):
        c = c + 1
        i = i + 1
        print("Too big")
    else:
        c = c + 1
        i = i + 1
        print("Too small")
    if(i<=3):
        n = int(input("Guess: "))
if(i>3):
    print("You lose. The number was " + str(s))

if(n==s and i<=3):
    print("You guessed in " + str(i) + " tries")


