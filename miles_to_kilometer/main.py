from tkinter import *
window = Tk()
window.title("Miles to Kilometer Calculator")
window.minsize(width=200, height=00)

label_is_equal = Label(text= "is equal to")
label_is_equal.grid(column=1,row=1)

input = Entry(width= 10)
input.grid(column=2, row=0)

label_in_miles = Label(text= "Miles")
label_in_miles.grid(column=3, row=0)

label_in_km = Label(text= "Km")
label_in_km.grid(column=3, row=1)

label_num = Label(text= "0")
label_num.grid(column=2, row=1)
def calculate():
    miles = int(input.get())
    km = round(1.609 * miles)
    label_num.config(text=str(km))

button = Button(text= "Calculate", command=calculate)
button.grid(column=2, row=2)


window.mainloop()