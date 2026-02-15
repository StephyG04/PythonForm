import tkinter
root = tkinter.Tk()
root.geometry("300x300")

root.title("Happy Mood")

instruction= tkinter.Label(root, text="Press Happy")
instruction.pack()

entry = tkinter.Entry(root)
entry.pack()

label_var = tkinter.StringVar()
label = tkinter.Label(root, textvariable=label_var)
label.pack()


def show_input(event=None):
    value = entry.get()

    if value == "happy":
        label_var.set(":)")

    else:
        label_var.set(":(")

root.bind("<Return>", show_input)
button = tkinter.Button(root, text="happy", command=show_input)
button.pack()


root.mainloop()