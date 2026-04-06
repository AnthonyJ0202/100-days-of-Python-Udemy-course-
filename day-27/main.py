import tkinter
window = tkinter.Tk()
window.title("My first GUI program")
window.minsize(width=500, height=300)

#label
my_label = tkinter.Label(text= "I am a label", font=("Ariel", 24, "bold"))
my_label.grid(column=0, row= 0)

my_label["text"] = "New text"

#Button
def button_clicked():
    my_label["text"] = input.get()

button = tkinter.Button(text= "click me!", command=button_clicked)
button.grid(column=1,row=1)

button_2 = tkinter.Button(text= "New Button", command=button_clicked)
button_2.grid(column=2,row=0)

#Entry
input = tkinter.Entry(width=10)
input.grid(column=3,row=3)
input.get()
window.mainloop()