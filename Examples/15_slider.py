import tkinter
root = tkinter.Tk()



slider_value = tkinter.IntVar(value=0)
slider = tkinter.Scale(root,
    from_=0,
    to=100,
    orient=tkinter.HORIZONTAL,
    variable=slider_value

)
slider.pack()

root.mainloop()

slider_value = tkinter.IntVar(value=0)
slider = tkinter.Scale(root,
    from=0,
    to=10,
    orient=tkinter.HORIZONTAL,

)