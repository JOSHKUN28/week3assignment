starting_point=int(input('Enter your starting score: '))
print(f"Welcome, player! Starting score: {starting_point}")
total=starting_point
if starting_point>=500:
    print("Rank: Elite")
else:
    print("Rank: Rookie")
while True:
    print("[1] Earn points [2] Spend points [3] Check score [4] Quit")
    choice=int(input("Your choice: "))
    if choice==1:
        earned=int(input("Points earned: "))
        total=starting_point+earned
        if earned>0:
            print(f"Great job! New score: {total}")
        else:
            print("Invalid amount. Please enter a positive value.")
    if choice==2:
        spent=int(input("Points to spend: "))
        if spent<0:
            print("Invalid amount. Please enter a positive value.")
        elif spent>total:
            print(f"Not enough points. Current score: {total}")
        else:
            total-=spent
            print(f"Spent {spent} points. New score: {total}")
    if choice==3:
        print(f"Current score: {total}")
    if choice==4:
        print(f"Game over! Final score: {total}")
        break








    


    
