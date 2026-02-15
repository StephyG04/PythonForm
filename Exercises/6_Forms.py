import tkinter, json

root = tkinter.Tk()
root.geometry("400x300")

#NAME & AGE
name_var = tkinter.StringVar()
name_label = tkinter.Label(root, text="Name", anchor="nw", width=20)
name_entry = tkinter.Entry(root, textvariable=name_var)

age_var = tkinter.IntVar()
age_label = tkinter.Label(root, text="Age", anchor="nw", width=20)
age_entry = tkinter.Entry(root, textvariable=age_var)

#Preferred Theme

theme_label = tkinter.Label(root, text="Preferred Theme", anchor="nw", width=20)
theme_var = tkinter.StringVar(value=0)
radio1 = tkinter.Radiobutton(root, text= "Light", variable=theme_var, value="Light")
radio2 = tkinter.Radiobutton(root, text= "Dark", variable=theme_var, value="Dark")


#CHECKBOX
checkbox_var = tkinter.BooleanVar()
checkbox = tkinter.Checkbutton(root, text= "Subscribe to newsletter", variable=checkbox_var)


#SLIDER
slider_label = tkinter.Label(root, text="Rate Us", anchor="nw", width=20)
slider_value = tkinter.IntVar(value=0)
slider = tkinter.Scale(root,
    from_=0,
    to=10,
    orient=tkinter.HORIZONTAL,
    variable=slider_value

)

#FUNCTION
def submit():
    record = {
        "Name": name_var.get(),
        "Age": age_var.get(),
        "Preferred Theme": theme_var.get(),
        "Subscribe to newsletter": checkbox_var.get(),
        "Rate Us": slider_value.get()
    }

    with open("record.json", "w") as outfile:
        json.dump(record, outfile)



#SUBMIT
button = tkinter.Button(root,text="Submit", command=submit)


#GRIDS
name_label.grid(row=0, column=0)
name_entry.grid(row=0, column=1)
age_label.grid(row=1, column=0)
age_entry.grid(row=1, column=1)
theme_label.grid(row=2, column=0)
radio1.grid(row=2, column=1)
radio2.grid(row=2, column=2)
checkbox.grid(row=3, column=1)
slider_label.grid(row=4, column=0)
slider.grid(row=4, column=1)
button.grid(row=5, column=1)


root.mainloop()
