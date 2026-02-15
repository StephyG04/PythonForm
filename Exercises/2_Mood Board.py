import tkinter
root = tkinter.Tk()

root.title("Mood Board")

left = tkinter.Label(root,
    text=":) Happy",
    font=("Arial",20),
    bg="green",
    fg="white",
    padx=20,
    pady=20,
                     )

left.pack(side="left")


right = tkinter.Label(root,
    text=":( Sad",
    font="Arial, 20",
    bg="blue",
    fg="white",
    padx=20,
    pady=20,

                      )

right.pack(side="right")

root.mainloop()