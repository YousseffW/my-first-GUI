from tkinter import *
from tkinter import messagebox
root = Tk()
root.title("GAME MENU")
root.geometry("500x500")
root.config(bg="black")

def start():
    messagebox.showinfo("Start Game", "there is no GAME!")
    
def options():
    messagebox.showinfo("options", "there is no Options!")

mylable = Label(root, text="game menu", font="(Helvatica), 20", fg="white" ,bg="black")
mylable.pack()
mylable.config()


mybutton = Button(root, text="START GAME", fg="black", bg="white", font="(Helvatica), 15", width="20", command=start)
mybutton.pack(pady=20)


mybutton1 = Button(root, text="Options", fg="black", bg="white", font="(Helvatica), 15", width="20", command=options)
mybutton1.pack(pady=20)


mybutton2 = Button(root, text="EXIT", fg="red", bg="white", font="(Helvatica), 15", width="20", command=exit)
mybutton2.pack(pady=20)

root.mainloop()