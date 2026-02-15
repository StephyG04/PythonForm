import tkinter
root = tkinter.Tk()
root.geometry("400x300")

root.title("Password Checker")
instruction= tkinter.Label(root, text="Enter your Password:")
instruction.pack()

entry = tkinter.Entry(root, show="*")
entry.pack()

label_var = tkinter.StringVar( value="Enter your password and press Enter.")
label = tkinter.Label(root, textvariable=label_var)
label.pack()

def show_input(event):
    value = entry.get()

    if  value == "Hello":
        label_var.set("Password correct! Access granted")

    else:
        label_var.set("Incorrect Password")


root.bind("<Return>", show_input)
root.mainloop()