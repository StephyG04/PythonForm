import tkinter

root = tkinter.Tk()
root.title("Full Counter")
root.geometry("200x200")

count = tkinter.IntVar(root, value=0)
label = tkinter.Label(root, textvariable=count)
label.grid(row=25, column=25)

def increment():
    add_value = count.get() + 1
    count.set(add_value)

def decrement():
    minus_value = count.get() - 1
    count.set(minus_value)

def clear():
    clear_value = 0
    count.set(clear_value)


addbutton =tkinter.Button(root, text=" + ", command=increment)
addbutton.grid(side="left")

minusbutton =tkinter.Button(root, text=" - ", command=decrement)
minusbutton.pack(side="right")

clearbutton =tkinter.Button(root, text=" Clear ", command=clear)
clearbutton.pack()

root.mainloop()
