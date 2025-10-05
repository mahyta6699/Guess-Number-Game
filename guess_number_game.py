# Number Guessing Game By User!


from random import randint #for chooseing a random by computer
import os #for staying in program when it done!

def user_guess_number_point():#define the function
    
    number = randint(1,10) # choose a randon number between 1 to 10 
    
    point = 3 # number of times that user able to guess

    #print descriptions
    print('Number Guessing Game')
    print('The Computer choose a number between 1 to 10 ! \nYou have to guess the number!')     
    print(f'Your chances to guess =  {point}')     
    
    while True : 
    
        try: # if user type the correct value
        
            user_guess = int(input('Type a number between 1 to 10 : ')) # to get input from user!
            
        except ValueError: # if the user type incorrect value
        
            print('You have to enter just integer number!')
            continue
        
        if user_guess > 10 or user_guess < 1: #  if user type a number over than 10 and lower than 1
            print('XXX Wrong number XXX \nChoose a number between 1 to 10')
            continue 
        
        if user_guess == number: # if user guess the chosen number
            print('***Congratulations***\n***You Win***')
            print(f'The number is {number}')
            print('*The End*')
            break
        
        elif user_guess > number: # If the user number is larger than computer number
        
            point -= 1 # loose a point because of the wrong answere
            
            if point == 0: # if the user loose all points
                print(f'Your chance is over!\nThe number was {number}')
                again = input('Would you like yo play again?\n_Yes\n_No\n+') #Ask user wanna play again?
                if again == 'yes':
                    user_guess_number_point()
                else:# if again == no
                    print('*End of the Game*')
                    break
                
            print(f'No! It\'s smaller!\n Your chance = {point}')

        else: # if the user number is smaller than computer number
        
            point -=1 
            
            if point == 0: 
                print(f'Your chance is over!\nThe number was {number}')
                again = input('Would you like yo play again?\n_Yes\n_No\n+') #Ask user wanna play again?
                if again == 'yes':
                    user_guess_number_point()
                else:# if again == no
                    print('*End of the Game*')
                    break
                
            print(f'No! It\'s larger!\nYour chance = {point}')
        

    os.system('pause') # the program doesn't exit till user press any key
    
user_guess_number_point() # calling the function
