#Juthamas 2/1 001
#โปรแกรมคำนวณ BMI

from tkinter import *

dbt = Tk()
dbt.title("BMI Calculator")
dbt.geometry('500x400')
dbt.option_add('*Font','"Kanit" 16') #กำหนด font และขนาด font
dbt.configure(bg="#2EA9C1") #กำหนดสีพื้นหลังหน้าต่างโปรแกรม
dbt.iconbitmap('1234.ico') #icon โปรแกรม

Label(dbt,text='ชื่อตัวเอง สธด.... รหัส...',bg="yellow",fg="red").grid()
#ชื่อ
L1 = Label(dbt,text='น้ำหนัก (Kg)',bg="#FFFFFF",fg="#000000").grid(row=1,column=0)
#Textbox ชื่อ
txt1 = StringVar()
Entry(dbt,textvariable=txt1).grid(row=1,column=1)
#ชื่อ
L2 = Label(dbt,text='ส่วนสูง (m)').grid(row=1,column=2)
#Textbox ชื่อ
txt2 = StringVar()
Entry(dbt,textvariable=txt2).grid(row=1,column=3)

def calculator():
    w = float(txt1.get())
    h = float(txt2.get())
    result = float('%.2f' % (w/h**2))

    #กำหนดเงื่อนไข
    if result > 30:
        txt = 'อ้วนมาก'
    elif result >= 25.0:
        txt = 'อ้วน'
    elif result >= 23.0:
        txt = 'น้ำหนักเกินมาตรฐาน'
    elif result >= 18.5:
        txt = 'สมส่วน'
    else :
        txt = 'ต่ำกว่าเกณฑ์'

    Label(dbt,text='สภาวะของคุณคือ : ' + txt).grid()

btn = Button(dbt,text='คำนวณค่า BMI',command=calculator).grid()

dbt.mainloop()
