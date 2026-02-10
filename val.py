import time
import sys
import os
import webbrowser

def typewriter(text, speed=0.04):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(speed)
    print("\n")

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def start_quest():
    clear_screen()
    # Personalized Header
    print("""
    *****************************************
    * VALENTINE_OS : VERSION 2.26    *
    * SUBJECT: MY FAVORITE LOVEY     *
    *****************************************
    """)
    typewriter("❤️  INITIALIZING HEART_DRIVE...", 0.06)
    time.sleep(1)
    
    typewriter("Welcome, Lovey.")
    typewriter("I've encrypted your gift location within our memories.")
    typewriter("You must verify your identity to proceed.")

    # --- LEVEL 1: THE START ---
    while True:
        print("\n" + "="*40)
        typewriter("LEVEL 1: THE ORIGIN")
        typewriter("Where did we have our first date?")
        ans1 = input(" >> ").lower().strip()
        
        if "esplanade" in ans1:
            typewriter("✅ Correct. Walking there with you is still my favorite memory.")
            break
        elif "hint" in ans1:
            typewriter("💡 HINT: It's a beautiful walk by the water...")
        else:
            typewriter("❌ System Error: Memory not found. Try again.")

    # --- LEVEL 2: THE GAMES ---
    while True:
        print("\n" + "="*40)
        typewriter("LEVEL 2: BATTLE BUDDIES")
        typewriter("What is our favorite game to play together?")
        ans2 = input(" >> ").lower().strip()
        
        if "mobile legends" in ans2 or "ml" in ans2:
            typewriter("✅ Victory! I'd always choose you for my team.")
            break
        elif "hint" in ans2:
            typewriter("💡 HINT: Welcome to the Land of Dawn!")
        else:
            typewriter("❌ Defeat. Check your build and try again.")

    # --- LEVEL 3: THE CINEMA ---
    while True:
        print("\n" + "="*40)
        typewriter("LEVEL 3: PRIVATE SCREENING")
        typewriter("What app do we use for our private movie nights?")
        ans3 = input(" >> ").lower().strip()
        
        if "lok lok" in ans3 or "loklok" in ans3:
            typewriter("✅ Correct. Best movie dates happen in our private room.")
            break
        elif "hint" in ans3:
            typewriter("💡 HINT: It starts with L and we watch everything there.")
        else:
            typewriter("❌ Buffer Error. Try the other app!")

    # --- LEVEL 4: THE VOW ---
    while True:
        print("\n" + "="*40)
        typewriter("LEVEL 4: THE FINAL KEY")
        typewriter("What do we always say before sleeping, aside from goodnight?")
        ans4 = input(" >> ").lower().strip()
        
        if "i love you" in ans4:
            typewriter("✅ Identity Confirmed. I love you too, more than anything.")
            break
        elif "hint" in ans4:
            typewriter("💡 HINT: Three simple words we never miss.")
        else:
            typewriter("❌ Access Denied. Listen to your heart.")

    # --- THE FINALE ---
    clear_screen()
    print("*"*50)
    typewriter("🎉 DECRYPTION COMPLETE: GIFT FOUND 🎉", 0.08)
    print("*"*50)
    time.sleep(1)
    
    typewriter("Final Instructions for my Lovey:")
    typewriter("1. keep going.")
    typewriter("2. never give up.")
    typewriter("3. i love you always.") 
    
    # YOU CAN CHANGE THE GIFT LOCATION BELOW:
    print("\n-----------------------------------------")
    typewriter("LOCATION: come to me, and you'll find me waiting with open arms.")
    print("-----------------------------------------")
    
    # Replace the link below with a song or a photo of you two
    # webbrowser.open("https://www.youtube.com/watch?v=dQw4w9WgXcQ") 
    
    input("\n[Press Enter to close the connection, I love you!]")

if __name__ == "__main__":
    start_quest()