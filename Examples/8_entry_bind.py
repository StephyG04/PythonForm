import tkinter
root = tkinter.Tk()
root.geometry("300x300")


entry = tkinter.Entry(root)
entry.pack()


def show_input(event):
    print ("Enter pressed:)")

root.bind("<Return>", show_input)
root.mainloop()