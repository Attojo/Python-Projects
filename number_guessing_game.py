import random

outer_limit=int(input('Enter the outer limit of number you want to guess: '))

n=random.randint(1, outer_limit)
ndu=outer_limit
ndl=1

guess=int(input('Enter your guess: '))
g=0
while guess != n:
    if guess > n:
        print(f'WRONG!! The number is less than {guess}')
        if guess < ndu:
            ndu= guess
        print(f'Number is between {ndl} and {ndu}')

    elif guess<n:
        print(f'Wrong!! The number is greater than {guess}')
        if guess > ndl:
            ndl= guess
        print(f'Number is between {ndl} and {ndu}')

    g+=1
    guess=int(input('Enter your guess: ')) 

else:
    g+=1
    print("You got it!!!")
    print(f'No of guess: {g}')