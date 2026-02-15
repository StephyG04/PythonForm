import tkinter
root = tkinter.Tk()
root.title("Hello World Application")
root.geometry("800x400")

label = tkinter.Label(root, text="Hello World")
label.pack()

new_label = tkinter.Label(root, text="Welcome")
new_label.pack()

root.mainloop()