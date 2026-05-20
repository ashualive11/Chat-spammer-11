import time
from tkinter import *
import pyautogui
import pyperclip


Window = Tk()
Window.geometry("450x600")
Window.title("Message spammer")


inputmessage = Entry(font=("JetBrains Mono",24),fg="Black")
inputmessage.place(x=40,y=280)

a1 = Entry(font=("JetBrains Mono",10),fg="Black")
a1.place(x=40,y=340)

def StartHyper1():
   i3 = 0
   a = inputmessage.get()
   a2 = a1.get()
   pyperclip.copy(a)
   time.sleep(5)
   while i3 < int(a2):
    pyautogui.hotkey("ctrl","v")
    time.sleep(0.1)
    pyautogui.press("enter")
    i3 += 1
   

StartHyper = Button(text="Starthyper",font=("JetBrains Mono",10),fg="Black",command=StartHyper1)
def HyperButton1():
   StartHyper.place(x=15,y=500)


def Startspam():
    a = a1.get()
    a2 = inputmessage.get()
    i = 0
    time.sleep(3)
    while i < int(a):
     pyautogui.write(a2)
     pyautogui.press("enter")
     i += 1

label = Label(text="Start Spam",font=("JetBrains Mono",60),fg="Black")
label.place(x=20,y=70)

StartButton = Button(text="Start",font=("JetBrains Mono",40),fg="Black",command=Startspam)
StartButton.place(x=150,y=400)

HyperButton = Button(text="Hypermod",font=("JetBrains Mono",40),fg="Black",command=HyperButton1)
HyperButton.place(x=150,y=500)
Window.mainloop()

