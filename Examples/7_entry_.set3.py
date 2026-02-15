import tkinter
root = tkinter.Tk()
root.geometry("300x300")


entry = tkinter.Entry(root)
entry.pack()

label_var = tkinter.StringVar()
label = tkinter.Label(root, textvariable=label_var)
label.pack()


def show_input(event):
    value = entry.get()

    if value == "happy"
        label_var.set(":)")

    else value == "sad"
        label_var.set(":)")


root.bind("<Return>", show_input)
root.mainloop()