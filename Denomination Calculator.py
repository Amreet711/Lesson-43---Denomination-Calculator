# 1) Import required libraries:
#    a) Import everything from `tkinter` to build the GUI.
#    b) Import `messagebox` from tkinter to show popup messages.
#    c) Import `Image` and `ImageTk` from PIL to load and display images.
from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
# 2) Create the main window using `root = Tk()`.
root = Tk()
# 3) Set main window properties:
#    a) Set title as "Denomination Counter".
#    b) Set background color to "light blue".
#    c) Set window size to 650x400.
root.title("Denomination Counter")
root.configure(bg="light blue")
root.geometry("650x400")
# 4) Load and display an image on the main window:
#    a) Open the image file "app_img.jpg" using `Image.open()`.
#    b) Resize the image to (300, 300).
#    c) Convert the image to a Tkinter compatible format using `ImageTk.PhotoImage()`.
#    d) Create a Label widget with the image and place it on the window.
image = Image.open("app_img.jpg")
image = image.resize((300,300))
image = ImageTk.PhotoImage(image)
label = Label(root, image=image, bg="paleturquoise")
label.place(x=180, y=20)
# 5) Add a welcome label (`label1`) below the image with a greeting message.
label1 = Label(root, text="Welcome to the Denomination Counter")
label1.place(relx=0.5, y=340, anchor=CENTER)
# 6) Define a function `msg()` to show a confirmation messagebox:
#    a) Use `messagebox.showinfo()` to ask the user if they want to calculate denominations.
#    b) If the user clicks "ok", call `topwin()` to open the calculator window.
def msg():
    message = messagebox.showinfo("Alert", "Do you want to open the denomination calculator?")
    if message == "ok":
        topwin()
# 7) Create a button `button1` on the main window:
#    a) Set its text to "Let's get started!".
#    b) Set `command=msg` so clicking the button calls the `msg()` function.
#    c) Set button background and text color.
#    d) Place the button at the bottom.
button1 = Button(root, text="Let's Get Started!", command=msg, bg="lightblue", fg="paleturquoise")
button1.place(x=260, y=360)
# 8) Define a function `topwin()` to open a new (top-level) window:
#    a) Create a new window using `top = Toplevel()`.
#    b) Set its title, background color, and size.
def topwin():
    top = Toplevel()
    top.title("Denomination Calculator")
    top.configure(bg="lightgrey")
    top.geometry("600x350+50+50")
# 9) Add input widgets in the top window:
#    a) Create a label asking the user to "Enter total amount".
#    b) Create an Entry box `entry` for the user to type the amount.
    lbl = Label(top, text="Enter total amount", bg="lightgrey")
    ent = Entry(top)
# 10) Add labels and entry boxes to show denomination note counts:
#     a) Create a heading label describing the output.
#     b) Create labels for denominations: 2000, 500, and 100.
#     c) Create three entry boxes (`t1`, `t2`, `t3`) to display results.
    lbl = Label(top, text="Here are number of notes for each denomination", bg="light grey")
    l1 = Label(top, text="2000", bg="light grey")
    l2 = Label(top, text="500", bg="light grey")
    l3 = Label(top, text="100", bg="light grey")
    t1 = Entry(top)
    t2 = Entry(top)
    t3 = Entry(top)
# 11) Define a nested function `calculator()` inside `topwin()`:
#     a) Try to convert the entered amount to an integer.
#     b) Calculate number of 2000 notes using integer division (`//`) and update remaining amount using `%`.
#     c) Calculate number of 500 notes similarly.
#     d) Calculate number of 100 notes similarly.
#     e) Clear previous values in output entry boxes using `delete()`.
#     f) Insert the calculated note counts into `t1`, `t2`, and `t3`.
#     g) If input is invalid, show an error popup using `messagebox.showerror()`.
    def calculator():
        try:
            amount = int(ent.get())
            note2000 = amount // 2000
            amount %= 2000
            note500 = amount // 500
            amount %= 500
            note100 = amount // 100
            t1.delete(0, END)
            t2.delete(0, END)
            t3.delete(0, END)
            t1.insert(END, str(note2000))
            t2.insert(END, str(note500))
            t3.insert(END, str(note100))
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number.")
# 12) Create a "Calculate" button in the top window:
#     a) Set `command=calculator` so clicking it performs the calculation.
    btn = Button(top, text="Calculate", command=calculator, bg="brown", fg="white")
# 13) Place all widgets in the top window using `.place()` at fixed coordinates.
    label.place(x=230, y=50)

    ent.place(x=200, y=80)
    btn.place(x=240, y=120)
    lbl.place(x=140, y=170)
    l1.place(x=180, y=200)
    l2.place(x=180, y=230)
    l3.place(x=180, y=260)
    t1.place(x=270, y=200)
    t2.place(x=270, y=230)
    t3.place(x=270, y=260)
# 14) Start the event loop for the top window using `top.mainloop()`.
    top.mainloop()
# 15) Start the main GUI event loop using `root.mainloop()`
#     so the main window stays open and responds to user actions.
root.mainloop()