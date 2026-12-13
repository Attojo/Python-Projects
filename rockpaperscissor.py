import random

rounds=int(input('How many rounds do you want do play? '))
comp=0 
user=0 
draw=0
print('Enter 1 for rock, 2 for paper, 3 for scissors')
for i in range(rounds):
    comp_input=str(random.randint(1,3))
    user_input=input('Enter your choice: ')

    if user_input == '1':
        if comp_input=='1':
            print('Both chose rock. Its a draw.')
            draw+=1

        elif comp_input=='2':
            print('Computer chose paper and you chose rock. Computer wins.')
            comp+=1

        elif comp_input=='3':
            print('Computer chose paper and you chose rock. You win.')
            user+=1

    elif user_input == '2':
            if comp_input=='1':
                print('Computer chose rock and you chose paper. You win.')
                user+=1
    
            elif comp_input=='2':
                print('Both chose paper. Its a draw')
                draw+=1
    
            elif comp_input=='3':
                print('Computer chose scissor and you chose paper. Computer wins.')
                comp+=1

    else:
        if comp_input=='1':
            print('Computer chose rock and you chose scissor. Computer win.')
            comp+=1
            
        elif comp_input=='2':
            print('Computer chose paper and you chose scissor. You win')
            user+=1
            
        elif comp_input=='3':
            print('Both chose paper. Its a draw')
            draw+=1

winrate=(user/rounds)*100.0
print('**********RESULTS**********')
print('User wins:',user)
print('Computer wins:',comp)
print('Draws:',draw)
print(f'Winrate: {winrate:.2f}')

