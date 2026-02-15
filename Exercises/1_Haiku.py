import tkinter
root = tkinter.Tk()

root.title("Phyton Haiku")
root.geometry("500x500")

message = """
Loops within loops spin,
A silent function returns,
The logic is clear.
"""

label = tkinter.Label(root, text=message)
label.pack()

root.mainloop()