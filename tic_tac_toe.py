import tkinter as tk
from tkinter import messagebox

# 1. Function to check if a player has won the game
def check_winner():
    global winner
    # Define all 8 possible winning combinations (3 rows, 3 columns, 2 diagonals)
    combos = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Columns
        [0, 4, 8], [2, 4, 6]              # Diagonals
    ]
    
    for combo in combos:
        # Check if the text matches across all 3 indices and is not empty
        if buttons[combo[0]]['text'] == buttons[combo[1]]['text'] == buttons[combo[2]]['text'] != "":
            winner = True
            # Highlight the winning sequence in green
            buttons[combo[0]].config(bg="green")
            buttons[combo[1]].config(bg="green")
            buttons[combo[2]].config(bg="green")
            
            # Show popup message with the winner's name
            messagebox.showinfo("Tic Tac Toe", f"Player {buttons[combo[0]]['text']} Wins!")
            root.destroy()
            return

    # Check for a draw if all spots are filled and there is no winner
    if all(button['text'] != "" for button in buttons):
        messagebox.showinfo("Tic Tac Toe", "It's a Tie / Draw!")
        root.destroy()

# 2. Function to handle button click events
def button_click(index):
    if buttons[index]['text'] == "" and not winner:
        buttons[index]['text'] = current_player
        check_winner()
        toggle_player()

# 3. Function to switch turns between players X and O
def toggle_player():
    global current_player
    if current_player == "X":
        current_player = "O"
    else:
        current_player = "X"
    # Update the label showing whose turn it is
    label.config(text=f"Player {current_player}'s Turn")

# 4. Main Window Initialization
root = tk.Tk()
root.title("Tic Tac Toe")

current_player = "X"
winner = False

# 5. Create 9 grid buttons using List Comprehension
buttons = [
    tk.Button(root, text="", font=("normal", 20), width=6, height=2, 
              command=lambda i=i: button_click(i)) 
    for i in range(9)
]

# 6. Arrange the 9 buttons into a 3x3 grid layout
for index, button in enumerate(buttons):
    row = index // 3
    col = index % 3
    button.grid(row=row, column=col)

# 7. Add Status Label below the grid
label = tk.Label(root, text=f"Player {current_player}'s Turn", font=("normal", 16))
label.grid(row=3, column=0, columnspan=3)

# 8. Start the Application loop
root.mainloop()
