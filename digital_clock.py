import tkinter as tk
from time import strftime

# 1. Function to format and update time every second
def time():
    # Format includes: Hours, Minutes, Seconds, AM/PM, and Date on a new line (\n)
    string = strftime('%H:%M:%S %p \n %d-%m-%Y')
    label.config(text=string)
    # Call the time function again after 1000 milliseconds (1 second)
    label.after(1000, time)

# 2. Main Window Initialization
root = tk.Tk()
root.title("Digital Clock")

# 3. Create a Label widget to display the clock text
label = tk.Label(
    root, 
    font=("Calibri", 50, "bold"), 
    background="yellow", 
    foreground="black"
)

# 4. Pack the label into the center of the window
label.pack(anchor="center")

# 5. Call the time function to start the clock updates
time()

# 6. Start the Application loop
root.mainloop()
