import tkinter
root = tkinter.Tk()
root.geometry("300x300")


entry = tkinter.Entry(root)
entry.pack()


def show_input(event):
    value = entry.get()
    label = tkinter.Label(root, text=value)
    label.pack()

root.bind("<Return>", show_input)
root.bind("<space>", show_input)
root.mainloop()