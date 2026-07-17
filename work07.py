#Juthamas 2/1 001

from tkinter import *

main = Tk()
main.title("โปรแกรมบันทึกข้อมูลส่วนตัว") #ชื่อโปรแกรม
main.geometry('500x300') #ขนาดหน้าต่างโปรแกรม

#ชื่อ
L1 = Label(main,text='ชื่อ').grid(row=0,column=0)
#Textbox ชื่อ
txt1 = StringVar()
Entry(main,textvariable=txt1).grid(row=0,column=1)

#นามสกุล
L2 = Label(main,text='นามสกุล').grid(row=0,column=2)
#Textbox นามสกุล
txt2 = StringVar()
Entry(main,textvariable=txt2).grid(row=0,column=3)

#ระดับชั้น
L3 = Label(main,text='ระดับชั้น').grid(row=1,column=0)
#Textbox ระดับชั้น
txt3 = StringVar()
Entry(main,textvariable=txt3).grid(row=1,column=1)

#รหัส
L4 = Label(main,text='รหัส').grid(row=1,column=2)
#Textbox รหัส
txt4 = StringVar()
Entry(main,textvariable=txt4).grid(row=1,column=3)

def ShowMessage():
    T1 = txt1.get()
    T2 = txt2.get()
    T3 = txt3.get()
    T4 = txt4.get()
    Label(main,text='คุณชื่อ'+T1+' '+T2).grid()
    Label(main,text='ระดับชั้น'+T3+' '+'รหัส'+T4).grid()

btn1 = Button(main,text='บันทึก',command=ShowMessage).grid(row=2,column=2)

main.mainloop()