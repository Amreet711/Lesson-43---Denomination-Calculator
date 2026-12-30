# 1) Import required libraries:
#    a) Import everything from `tkinter` to build the GUI.
#    b) Import `messagebox` from tkinter to show popup messages.
#    c) Import `Image` and `ImageTk` from PIL to load and display images.

# 2) Create the main window using `root = Tk()`.

# 3) Set main window properties:
#    a) Set title as "Denomination Counter".
#    b) Set background color to "light blue".
#    c) Set window size to 650x400.

# 4) Load and display an image on the main window:
#    a) Open the image file "app_img.jpg" using `Image.open()`.
#    b) Resize the image to (300, 300).
#    c) Convert the image to a Tkinter compatible format using `ImageTk.PhotoImage()`.
#    d) Create a Label widget with the image and place it on the window.

# 5) Add a welcome label (`label1`) below the image with a greeting message.

# 6) Define a function `msg()` to show a confirmation messagebox:
#    a) Use `messagebox.showinfo()` to ask the user if they want to calculate denominations.
#    b) If the user clicks "ok", call `topwin()` to open the calculator window.

# 7) Create a button `button1` on the main window:
#    a) Set its text to "Let's get started!".
#    b) Set `command=msg` so clicking the button calls the `msg()` function.
#    c) Set button background and text color.
#    d) Place the button at the bottom.

# 8) Define a function `topwin()` to open a new (top-level) window:
#    a) Create a new window using `top = Toplevel()`.
#    b) Set its title, background color, and size.

# 9) Add input widgets in the top window:
#    a) Create a label asking the user to "Enter total amount".
#    b) Create an Entry box `entry` for the user to type the amount.

# 10) Add labels and entry boxes to show denomination note counts:
#     a) Create a heading label describing the output.
#     b) Create labels for denominations: 2000, 500, and 100.
#     c) Create three entry boxes (`t1`, `t2`, `t3`) to display results.

# 11) Define a nested function `calculator()` inside `topwin()`:
#     a) Try to convert the entered amount to an integer.
#     b) Calculate number of 2000 notes using integer division (`//`) and update remaining amount using `%`.
#     c) Calculate number of 500 notes similarly.
#     d) Calculate number of 100 notes similarly.
#     e) Clear previous values in output entry boxes using `delete()`.
#     f) Insert the calculated note counts into `t1`, `t2`, and `t3`.
#     g) If input is invalid, show an error popup using `messagebox.showerror()`.

# 12) Create a "Calculate" button in the top window:
#     a) Set `command=calculator` so clicking it performs the calculation.

# 13) Place all widgets in the top window using `.place()` at fixed coordinates.

# 14) Start the event loop for the top window using `top.mainloop()`.

# 15) Start the main GUI event loop using `root.mainloop()`
#     so the main window stays open and responds to user actions.