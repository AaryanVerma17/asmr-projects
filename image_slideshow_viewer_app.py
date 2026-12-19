import tkinter as tk
import itertools
import time
from PIL import Image, ImageTk

# 1. Function to update the image in the label widget
def update_image():
    # Grab the next PhotoImage object from the infinite cycle iterator
    img = next(slide_show)
    label.config(image=img)
    label.image = img  # Keep a reference to prevent garbage collection
    root.update()      # Force the Tkinter GUI window to refresh immediately
    time.sleep(3)      # Pause for 3 seconds before moving to the next image

# 2. Function to start the slideshow loop
def start_slideshow():
    # Loop over the total number of images to cycle through them
    for _ in range(len(image_paths)):
        update_image()

# 3. Main Window Initialization
root = tk.Tk()
root.title("Image Slideshow Viewer")

# 4. Define Image File Paths (Replace paths with your own local image locations)
# The 'r' before strings makes them raw strings to avoid backslash escaping issues
image_paths = [
    r"C:\Users\Sagar\Pictures\image1.jpg",
    r"C:\Users\Sagar\Pictures\image2.jpg",
    r"C:\Users\Sagar\Pictures\image3.jpg",
    r"C:\Users\Sagar\Pictures\image4.jpg",
    r"C:\Users\Sagar\Pictures\image5.jpg"
]

# Set standard dimensions for scaling (Square 1080x1080 frame)
IMAGE_SIZE = (1080, 1080)

# 5. Load and resize raw images using List Comprehension
images = [Image.open(path).resize(IMAGE_SIZE) for path in image_paths]

# 6. Convert resized images into Tkinter-compatible PhotoImage objects
photo_images = [ImageTk.PhotoImage(img) for img in images]

# 7. Create a Label widget to display the current image frame
label = tk.Label(root)
label.pack()

# 8. Create an infinite cycle iterator using itertools
slide_show = itertools.cycle(photo_images)

# 9. Create a Play Button to trigger the slideshow action sequence
play_button = tk.Button(root, text="Play Slideshow", command=start_slideshow)
play_button.pack()

# 10. Start the Application loop
root.mainloop()
