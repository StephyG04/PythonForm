import tkinter
root = tkinter.Tk()
root.title("Hello World Application")
root.geometry("800x400")

label = tkinter.Label(
    root,
    text="Hello World",
    font=("Chiller", 100),
    bg="black",
    fg= "red",
    padx=30,
    pady=30,
)


label.pack()

new_label = tkinter.Label(root, text="Welcome")
new_label.pack()

root.mainloop()