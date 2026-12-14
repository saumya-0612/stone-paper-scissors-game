import random  

print("""- STONE PAPER SCISSORS -
    BEST OF 3""")

options = ["stone" , "paper" , "scissors"]
comp_score = 0
user_score = 0
rounds = 1
while(rounds<=3):
    comp_choice = random.choice(options)
    user_choice = input(f"""    Round no. : {rounds} 
    enter your choice from 
    1 ) stone
    2 ) paper 
    3 ) scissors
    -->""" )


    print(f"""
    your choice is : {user_choice}
    computer choice is :{comp_choice} """)


    if(comp_choice == user_choice) :
        print(" its a DRAW !")
    
    elif(comp_choice == "stone" and user_choice == "paper"):
        user_score += 1 
        print(f"    YOU WON ROUND {rounds} !")
        print(f"""your score : {user_score}
cpu score : {comp_score}""")


    elif(comp_choice == "stone" and user_choice == "scissors"):
        comp_score += 1
        print(f"    YOU LOST ROUND : {rounds}!")
        print(f"""your score : {user_score}
cpu score : {comp_score}""")

    elif(comp_choice == "paper" and user_choice == "scissors"):
        user_score += 1 
        print(f"    YOU WON ROUND : {rounds}!")
        print(f"""your score : {user_score}
cpu score : {comp_score}""")


    elif(comp_choice == "paper" and user_choice == "stone"):
        comp_score += 1 
        print(f"YOU LOST ROUND : {rounds}!")
        print(f"""your score : {user_score}
        cpu score : {comp_score}""")

    elif(comp_choice == "scissors" and user_choice == "paper"):
        comp_score += 1
        print(f"    YOU LOST ROUND : {rounds}!")
        print(f"""your score : {user_score}
cpu score : {comp_score}""")

    elif(comp_choice == "scissors" and user_choice == "stone"):
        user_score += 1   
        print(f"    YOU WON ROUND : {rounds}!")
        print(f"""your score : {user_score}
cpu score : {comp_score}""")
    rounds +=1

    
if(comp_score > user_score):
    print("YOU LOST THE MATCH , TRY AGAIN . !")
elif(user_score > comp_score):
    print(" YAYY YOU WON THE MATCH !")     
else:
    print("ITS A DRAW !!")
    
    
