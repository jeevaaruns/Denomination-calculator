from tkinter import *

from tkinter import messagebox

root = Tk()

root.title("Denomination Counter")

root.geometry("400x250")

root.configure(bg="light blue")

Label(root,text= 'Denomination Calculator',bg= 'light grey',font= ('Arial',14,'bold')).pack(pady=20)


def open_calculator():
    top = Toplevel(root)
    top.title('Calculator')
    top.geometry("350x250")
    top.configure(bg="light grey")

    Label(top,text= 'Enter Total Amount',bg= 'light grey',font= ('Arial',14,'bold')).pack(pady=20)
    entry=Entry(top)
    entry.pack(pady=5)

    frame=Frame(top,bg='light grey')
    frame.pack(pady=10)

    Label(frame,text= '500',bg= 'light grey').grid(row=0,column=0)
    Label(frame,text= '100',bg= 'light grey').grid(row=1,column=0)
    Label(frame,text= '50',bg= 'light grey').grid(row=2,column=0)

    t1,t2,t3 = Entry(frame),Entry(frame),Entry(frame)

    t1.grid(row=0 , column=1)
    t2.grid(row=1 , column=1)
    t3.grid(row=2 , column=1)


    def calculate():
        try:
            amount=int(entry.get())

            note500 = amount // 500
            amount %= 500
            note100 = amount // 100
            amount %= 100
            note50 = amount // 50
            amount %= 50

            for box,value in [(t1 , note500),(t2 , note100),(t3 , note50)]:
                box.delete(0,END)
                box.insert(END,value)

        except ValueError:
            messagebox.showerror('Error','Enter a Valid number')  

    Button(top , text= 'Calculate' , command=calculate , bg='brown' , fg= 'white').pack(pady = 10)

def start():
    if messagebox.askokcancel('confirm', 'Calculate Denomination count ?'):
        open_calculator()


Button(root, text='Start', command=start, bg='brown', fg='white').pack()

root.mainloop()






