from tkinter import *
from random import randint
import tkinter.messagebox

#this will create output window
window = Tk()

#a title for the window
window.title('calendar')
#window size
window.geometry('600x600')
#bg color
window.configure(bg='white')
number= randint(1,51)

def button_confirm():
    myname = name_label_entrybox.get()
    tkinter.messagebox.showinfo('Welcome! ','Hello '+myname+" I'm thinking of a number between 1 and 50. You have to guess it.")

def guess_number():
    mynumber= int(number_label_entrybox.get())
    
    if mynumber < number:
        tkinter.messagebox.showinfo('Hint ','Your number is too low!')
    elif mynumber > number:
        tkinter.messagebox.showinfo('Hint ','Your number is too high!')
    elif mynumber == number:
        tkinter.messagebox.showinfo('Correct ',' You guessed it correctly! Well done.')















heading= Label(window,text='Guess the number!',width=20,bg='sky blue',font=('Ariel',20,'bold'))
heading.place(x=130,y=20)

name_label= Label(window,text='Enter your name',bg='orange',font=('Ariel',20,'bold'))
name_label.place(x=40,y=200)
name_label_entrybox= Entry(window,bg='yellow',font=('Ariel',17,'bold'))
name_label_entrybox.place(x=300,y=205)
confirm_button= Button(window,text='confirm',bg='sky blue',font=('Ariel',17,'bold'),command= button_confirm)
confirm_button.place(x=380,y=250)

number_label= Label(window,text='Enter your guess',bg='orange',font=('Ariel',20,'bold'))
number_label.place(x=40,y=350)
number_label_entrybox= Entry(window,bg='yellow',font=('Ariel',17,'bold'))
number_label_entrybox.place(x=300,y=355)
confirm_button2= Button(window,text='confirm',bg='sky blue',font=('Ariel',17,'bold'),command= guess_number)
confirm_button2.place(x=380,y=400)












window.mainloop()
