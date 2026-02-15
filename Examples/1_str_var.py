import tkinter

root = tkinter.Tk()
root.geometry("300x300")

label_var =tkinter.StringVar(value="Hello World")
label = tkinter.Label(root, textvariable=label_var)
label.pack()

label_var.set("New Value")

root.mainloop()