import random
import time
import sys

# ANSI Color Code Constants for the Terminal
GREEN = "\033[38;5;34m"
GOLD = "\033[38;5;214m"
WHITE = "\033[97m"
RESET = "\033[0m"

def clear_lines(count):
    """Clears a specific number of lines upward in the Linux terminal."""
    for _ in range(count):
        sys.stdout.write("\033[F\033[K")

def get_frames():
    """Returns the pixel art frames for the spinning coin."""
    # Frame 1: Full Face (Gold Rim, Green Center)
    f1 = f"""
       {GOLD}▄███████▄{RESET}
     {GOLD}▄██{GREEN}▀▀▀█▀▀▀{GOLD}██▄{RESET}
    {GOLD}███{GREEN}  █ ☪ █  {GOLD}███{RESET}
     {GOLD}▀██{GREEN}▄▄▄█▄▄▄{GOLD}██▀{RESET}
       {GOLD}▀███████▀{RESET}
    """
    
    # Frame 2: Angled / Turning
    f2 = f"""
         {GOLD}▄███▄{RESET}
       {GOLD}▄██{GREEN}▀█▀{GOLD}██▄{RESET}
      {GOLD}███{GREEN} ☪ {GOLD}███{RESET}
       {GOLD}▀██{GREEN}▄█▄{GOLD}██▀{RESET}
         {GOLD}▀███▀{RESET}
    """
    
    # Frame 3: Edge-on (Thin strip showing rotation)
    f3 = f"""
          {GOLD}▄█▄{RESET}
          {GOLD}███{RESET}
          {GOLD}███{RESET}
          {GOLD}███{RESET}
          {GOLD}▀█▀{RESET}
    """
    
    # Frame 4: Angled (Showing the Value side arriving)
    f4 = f"""
         {GOLD}▄███▄{RESET}
       {GOLD}▄██{GREEN}▀█▀{GOLD}██▄{RESET}
      {GOLD}███{WHITE}  5  {GOLD}███{RESET}
       {GOLD}▀██{GREEN}▄█▄{GOLD}██▀{RESET}
         {GOLD}▀███▀{RESET}
    """
    
    return [f1.strip("\n"), f2.strip("\n"), f3.strip("\n"), f4.strip("\n")]

def animate_flip():
    frames = get_frames()
    print(f"   {WHITE}🌀 Spinning Pakistani Coin...{RESET}\n")
    
    # Run the spin cycle 16 times to show a full rotation sequence
    for i in range(16):
        frame = frames[i % len(frames)]
        sys.stdout.write(frame + "\n")
        sys.stdout.flush()
        time.sleep(0.07)
        clear_lines(6) # Clears the 5 lines of pixel art + 1 text line

def main():
    # Large 8-bit Pixel Art Results
    heads_art = f"""
       {GOLD}▄███████▄{RESET}
     {GOLD}▄██{GREEN}▀▀▀▀▀▀▀{GOLD}██▄{RESET}
    {GOLD}███{GREEN}   ☾★   {GOLD}███{RESET}  {GREEN}👉 HEADS!{RESET}
     {GOLD}▀██{GREEN}▄▄▄▄▄▄▄{GOLD}██▀{RESET}  {WHITE}(Chand Sitara){RESET}
       {GOLD}▀███████▀{RESET}
    """
    
    # FIXED: Removed the stray characters breaking line 82
    tails_art = f"""
       {GOLD}▄███████▄{RESET}
     {GOLD}▄██{GREEN}▀▀▀▀▀▀▀{GOLD}██▄{RESET}
    {GOLD}███{WHITE}   ║5║  {GOLD}███{RESET}  {GREEN}👉 TAILS!{RESET}
     {GOLD}▀██{GREEN}▄▄▄▄▄▄▄{GOLD}██▀{RESET}  {WHITE}(5 Rupee Face){RESET}
       {GOLD}▀███████▀{RESET}
    """

    print(f"\n{GREEN}🇵🇰  8-BIT PAKISTANI COIN FLIPPER  🇵🇰{RESET}")
    print(f"{GOLD}======================================={RESET}")
    print("Press [ENTER] to flip! Type 'quit' to exit.\n")
    
    while True:
        user_input = input().strip().lower()
        if user_input == 'quit':
            print(f"\n{GREEN}Shukriya! Allah Hafiz.{RESET}\n")
            break
            
        # Clean up the terminal line from the user input
        sys.stdout.write("\033[F\033[K")
        
        # Play pixel spin
        animate_flip()
        
        # Output result
        result = random.choice([heads_art, tails_art])
        print(result.strip("\n"))
        print(f"\nPress [ENTER] to spin again... ")
        sys.stdout.write("\033[F")

if __name__ == "__main__":
    main()