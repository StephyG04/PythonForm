import tkinter

root = tkinter.Tk()

mood_var = tkinter.StringVar()
mood = tkinter.OptionMenu(
    root, mood_var,
    "Choice 1: Happy",
    "Choice 2: Sad",
    "Choice 3: Angry",
    "Choice 4: Afraid"
)

mood.pack()

def show_mood():
    current_mood = mood_var.get()
    print(current_mood)

button = tkinter.Button(root, text="Show mood", command=show_mood)
button.pack()


root.mainloop()