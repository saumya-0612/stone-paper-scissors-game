import random  

options = ["rock" , "paper" , "scissors"]

comp_choice = random.choice(options)
user_choice = input(""" enter your choice from 
1 ) rock
2 ) paper 
3 ) scissors
-->""" )


print(f"""your choice is : {user_choice}
computer choice is :{comp_choice} """)

if(comp_choice == user_choice) :
    print("its a DRAW !")

elif(comp_choice == "rock" and user_choice == "paper"):
    print(" YOU WIN !") 

elif(comp_choice == "rock" and user_choice == "scissors"):
    print("YOU LOST !")

elif(comp_choice == "paper" and user_choice == "scissors"):
    print("YOU WIN !")

elif(comp_choice == "paper" and user_choice == "rock"):
    print("YOU LOST !") 

elif(comp_choice == "scissors" and user_choice == "paper"):
    print("YOU LOST !")

elif(comp_choice == "scissors" and user_choice == "rock"):
    print("YOU WIN !")   
    
    