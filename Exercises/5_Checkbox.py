import tkinter

root = tkinter.Tk()

checkbox_var = tkinter.BooleanVar()
checkbox = tkinter.Checkbutton(root, text="Happy", variable=checkbox_var)
checkbox.pack()

def show_mood():
    value = checkbox_var.get()
    print(value)

button = tkinter.Button(root, text="Click Me", command=show_mood)
button.pack()

root.mainloop()

