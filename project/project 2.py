import random

def simple_cricket_game():
    print("Welcome to the  Cricket Game!")
    print("\nRules:")
    print("- You'll bat against the computer")
    print("You'll bat and try to score as many runs as possible.")
    print("On even numbers, you'll add runs. On odd numbers, you might get out!")
    
    
    total_runs = 0
    wickets = 0
    balls = 0
    
    while wickets < 10 and balls < 30:  
        balls += 1
        print(f"\nBall {balls}: You have {total_runs} runs and {wickets} wickets.")
        
        choice = input("Do you want to play (s)afe or (a)ggressive? ").lower()
        
        roll = random.randint(1, 6)
        
        if roll % 2 == 0:  
            runs = roll
            total_runs += runs
            print(f"You scored {runs} runs!")
        else: 
            out_chance = random.randint(1, 3) 
            if out_chance == 1:
                wickets += 1
                print("Oh no! You're out!")
            else:
                print("Good defense! No runs but you're safe.")
    
    print("\nGame Over!")
    print(f"Final Score: {total_runs} runs with {wickets} wickets in {balls} balls.")
    if total_runs > 50:
        print("Great batting! You scored well.")
    elif total_runs > 30:
        print("Good effort! Decent score.")
    elif total_runs > 0:
        print("Better luck next time!")
    else:
        print("Do you wanna play again")
simple_cricket_game()
