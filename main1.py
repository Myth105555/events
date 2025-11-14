from tkinter import*
from tkinter import messagebox
window=Tk()
window.geometry("400x400")
def msg():
    messagebox.showwarning("alert"," virus found")
def msg1():
    messagebox.showerror("Error"," error found")
def msg2():
    messagebox.showinfo("Info"," give information")
button=Button(window,text="scan for virus",command=msg)
button.place(x=40,y=50)
button=Button(window,text="check for error",command=msg1)
button.place(x=40,y=100)
button=Button(window,text="provide info",command=msg2)
button.place(x=40,y=150)
window.mainloop()



