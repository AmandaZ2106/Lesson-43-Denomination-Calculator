from tkinter import *

root=Tk()
root.title('Root window')
root.geometry('200x200')

def topwin():

    top=Toplevel()
    top.geometry('100x100')
    top.title('Top window')

    l2=Label(top,text='Top Window')

    l2.pack()

l=Label(root,text='This is root window')
btn=Button(root,text='click here to open a new window',command=topwin)

l.pack()
btn.pack()

root.mainloop()

