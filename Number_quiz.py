import random

# Colors for terminal
CYAN = '\033[96m'
YELLOW = '\033[93m'
GREEN = '\033[92m'
RED = '\033[91m'
BOLD = '\033[1m'
RESET = '\033[0m'

CREATOR = "Kingsford"

def main():
    print(f"{CYAN}{BOLD}")
    print("=" * 40)
    print(" 🎯 NUMBER MASTER GAME 🔢")
    print("=" * 40)
    print(f"{RESET}")
    print(f"{YELLOW}Created by: {CREATOR}{RESET}\n")
    
    print(f"{GREEN}I picked a number between 1 and 100{RESET}")
    print("You have 7 tries to guess it!\n")
    
    number = random.randint(1, 100)
    tries = 7
    
    while tries > 0:
        print(f"{YELLOW}Tries left: {tries}{RESET}")
        
        try:
            guess = int(input("Enter your guess: "))
        except ValueError:
            print(f"{RED}Enter a number only!{RESET}\n")
            continue
        
        if guess < 1 or guess > 100:
            print(f"{RED}Number must be 1-100!{RESET}\n")
            continue
            
        if guess == number:
            print(f"\n{GREEN}{BOLD}BOOM! YOU GOT IT! 🎉{RESET}")
            print(f"The number was: {number}")
            break
        elif guess < number:
            print(f"{CYAN}Too low! Go HIGHER ⬆️{RESET}\n")
        else:
            print(f"{CYAN}Too high! Go LOWER ⬇️{RESET}\n")
        
        tries -= 1
    
    if tries == 0:
        print(f"\n{RED}{BOLD}Game Over!{RESET}")
        print(f"The number was: {number}")
    
    print(f"\n{CYAN}Play again? Run: python number_master.py{RESET}")

if __name__ == "__main__":
    main()
