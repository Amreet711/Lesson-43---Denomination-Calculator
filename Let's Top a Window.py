# 1) Import everything from `tkinter` to create the GUI.
from tkinter import *
# 2) Create the main window using `root = Tk()`.
root = Tk()
# 3) Set main window properties:
#    a) Set window size using `root.geometry("400x300")`.
#    b) Set window title using `root.title("main")`.
root.geometry("400x300")
root.title("Main")
# 4) Define a function `topwin()` to open a new top-level window.
def topwin():
# 5) Inside `topwin()`:
#    a) Create a new window using `top = Toplevel()`.
#       (This creates a child window on top of the main window.)
#    b) Set the new window size using `top.geometry("180x100")`.
#    c) Set the new window title using `top.title("toplevel")`.
    top = Toplevel()
    top.geometry("180x100")
    top.title("Toplevel")
# 6) Add a label widget to the top-level window:
#    a) Create `l2 = Label(top, text="This is toplevel window")`.
#    b) Display it using `l2.pack()`.
    l2 = Label(top, text="This is a toplevel window")
    l2.pack()
# 7) Start the event loop for the top window using `top.mainloop()`.
#    (This keeps the top window active.)
    top.mainloop()
# 8) Create widgets in the main window:
#    a) Create a label `l` with text "This is root window".
#    b) Create a button `btn` with text "click here to open another window".
#       Set `command=topwin` so clicking the button opens the new window.
l = Label(root, text="This is the root window")
btn = Button(root, text="Click here to open another window", command=topwin)
# 9) Arrange the main window widgets using `pack()`:
#    a) Pack the label.
#    b) Pack the button.
l.pack()
btn.pack()
# 10) Start the main GUI event loop using `root.mainloop()`
#     so the main window stays open and responds to user actions.
root.mainloop()