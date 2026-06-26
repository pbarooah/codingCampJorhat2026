import tkinter as tk
import os
from PIL import Image, ImageTk # We must import these for resizing!

# --- GAME LOGIC & STATE ---
current_stage = "start"

# TARGET DIMENSIONS - Define how big your images should be
IMAGE_WIDTH = 450
IMAGE_HEIGHT = 330

def make_choice(choice):
    global current_stage
    
    # NESTED IF/ELSE LOGIC
    if current_stage == "start":
        if choice == 1:
            current_stage = "mars"
            update_screen("mars.png", "red", 
                          "You arrived at Mars!\nDo you explore the crater or the plains?", 
                          "Explore Crater", "Land on Plains")
        else:
            current_stage = "moon"
            update_screen("moon.png", "gray", 
                          "You arrived at the Moon!\nDo you plant a flag or collect rocks?", 
                          "Plant Flag", "Collect Rocks")
            
    else:
        if current_stage == "mars":
            if choice == 1:
                current_stage = "end"
                update_screen("water.png", "blue", 
                              "SUCCESS!\nYou found ancient frozen water in the crater!", 
                              "Play Again", "Quit")
            else:
                current_stage = "end"
                update_screen("storm.png", "orange", 
                              "OH NO!\nA massive dust storm hits. You must fly home.", 
                              "Play Again", "Quit")
        else:
            if current_stage == "moon":
                if choice == 1:
                    current_stage = "end"
                    update_screen("flag.png", "white", 
                                  "SUCCESS!\nYour flag looks great on the lunar surface!", 
                                  "Play Again", "Quit")
                else:
                    current_stage = "end"
                    update_screen("rocks.png", "darkgray", 
                                  "SUCCESS!\nYou found rare titanium ores!", 
                                  "Play Again", "Quit")
            else:
                if choice == 1:
                    reset_game()
                else:
                    window.destroy()

def reset_game():
    global current_stage
    current_stage = "start"
    update_screen("ship.png", "black", 
                  "Welcome to Space Explorer!\nWhere would you like to travel?", 
                  "Go to Mars", "Go to the Moon")

# --- GUI SETUP & HELPERS ---
def load_image(filename, fallback_color):
    """Loads and RESIZES an image if it exists, otherwise creates a colored placeholder."""
    
    if os.path.exists(filename):
        # 1. Load the original, massive image using Pillow
        pil_img = Image.open(filename)
        
        # 2. Resize it! (using antialiasing for better quality)
        resized_pil_img = pil_img.resize((IMAGE_WIDTH, IMAGE_HEIGHT), Image.LANCZOS)
        
        # 3. Convert the Pillow image into a Tkinter PhotoImage
        return ImageTk.PhotoImage(resized_pil_img)
    else:
        # Falls back to a colored box if the image is missing
        img = tk.PhotoImage(width=IMAGE_WIDTH, height=IMAGE_HEIGHT)
        img.put(fallback_color, to=(0, 0, IMAGE_WIDTH, IMAGE_HEIGHT))
        return img

def update_screen(image_file, fallback_color, text, btn1_text, btn2_text):
    """Updates the image, story text, and button text."""
    new_img = load_image(image_file, fallback_color)
    image_label.config(image=new_img)
    image_label.image = new_img 
    
    story_label.config(text=text)
    button1.config(text=btn1_text)
    button2.config(text=btn2_text)

# 1. Create the main window
window = tk.Tk()
window.title("Space Explorer Visual Novel")
window.geometry("500x650") # Give it some height for the text and buttons
window.config(bg="#1e1e2e")

# 2. Create the Image Area
image_label = tk.Label(window, bg="#1e1e2e")
image_label.pack(pady=20)

# 3. Create the Story Text Area
story_label = tk.Label(window, text="", font=("Arial", 14), bg="#1e1e2e", fg="white", justify="center")
story_label.pack(pady=10)

# 4. Create the Buttons Area
button_frame = tk.Frame(window, bg="#1e1e2e")
button_frame.pack(pady=10)

button1 = tk.Button(button_frame, text="", font=("Arial", 12), width=15, 
                    command=lambda: make_choice(1))
button1.grid(row=0, column=0, padx=10)

button2 = tk.Button(button_frame, text="", font=("Arial", 12), width=15, 
                    command=lambda: make_choice(2))
button2.grid(row=0, column=1, padx=10)

# Start the game
reset_game()

# Run the application
window.mainloop()