import time

print("="*40)
print("WELCOME TO SPACE EXPLORER")
print("="*40)

# Multi-line strings (""") allow us to draw ASCII art directly in Python
print("""
       / \\
      / _ \\
     | / \\ |
     ||   ||
     ||___||
     | --- |
     /___\\_\\
      !!!
""")
print("You are the captain of the starship Artemis.")
print("-" * 40)

print("\nWhere would you like to travel?")
print("Type '1' for Mars (The Red Planet)")
print("Type '2' for The Moon")

choice1 = input("> ")

if choice1 == "1":
    print("\nFiring thrusters for Mars! 🚀")
    time.sleep(1)
    
    # ASCII Art of a planet
    print("""
       .---.
     /  _ _  \\
    |  (   )  |
     \\  '-'  /
       '---'
    """)
    print("You have arrived at Mars. You see two landing sites.")
    print("Type '1' to explore a deep crater.")
    print("Type '2' to land on a flat plain.")
    
    choice_mars = input("> ")
    
    # NESTED IF / ELSE
    if choice_mars == "1":
        print("\nSUCCESS! 🎉")
        print("You found ancient frozen water in the crater!")
        print("""
           \\*\\*\\*/
            \\*/*/
             ||
           __||__
        """)
    else:
        # Nesting another if inside the else (replacing elif)
        if choice_mars == "2":
            print("\nOH NO! 🌪️")
            print("A massive dust storm hits! You must fly home.")
            print("""
             .  . * .
            * .  .  *
             . * . .
            """)
        else:
            print("\nInvalid command. The computer crashes and you float in space.")

else:
    # Nesting inside the very first else to handle the "Moon" option
    if choice1 == "2":
        print("\nFiring thrusters for the Moon! 🚀")
        time.sleep(1)
        print("""
            _..._
          .:::::::.
         :::::::::::
         :::::::::::
         `:::::::::'
           `':::''
        """)
        print("\nWhat is your plan?")
        print("Type '1' to plant a flag.")
        print("Type '2' to collect moon rocks.")
        
        choice_moon = input("> ")
        
        # NESTED IF / ELSE
        if choice_moon == "1":
            print("\nSUCCESS! 🏳️")
            print("Your flag looks great on the lunar surface!")
            print("""
               |~\\
               | |
               |/
               |
              ===
            """)
        else:
            if choice_moon == "2":
                print("\nSUCCESS! 🪨")
                print("You found rare titanium ores!")
                print("""
                 /\\/\\
                /    \\
                \\/\\/\\/
                """)
            else:
                print("\nInvalid command. The computer crashes and you float in space.")
                
    else:
        print("\nInvalid command. You never left Earth.")