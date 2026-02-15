import tkinter

root = tkinter.Tk()

radio_var = tkinter.StringVar(value=0)

radio1 = tkinter.Radiobutton(root, text="Happy", value="I am Happy", variable=radio_var)
radio2 = tkinter.Radiobutton(root, text="Sad", value="I am Sad", variable=radio_var)
radio3 = tkinter.Radiobutton(root, text="Neutral", value="I am Neutral", variable=radio_var)

radio1.grid(row=10, column=10)
radio2.grid(row=11, column=10)
radio3.grid(row=12, column=10)

def show_mood():
    current_mood = radio_var.get()
    print(current_mood)

button = tkinter.Button(root, text= "Show mood", command=show_mood)

root.mainloop()
