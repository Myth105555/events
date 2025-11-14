from tkinter import *
window=Tk()
window.title("events")
window.geometry("200x200")
def handle_click(events):
    print("the button was click")
button=Button(text="click me")
button.pack()
button.bind("<Button-1>",handle_click)
window.mainloop()