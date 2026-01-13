#gui - graphic user interface

from tkinter import *

root = Tk()
root.title("ชื่อโปรแกรม") #ชื่อโปรแกรม
root.geometry('500x200') #ขนาดหน้าต่างโปรแกรม
root.configure(bg="#2EA9C1") #กำหนดสีพื้นหลังหน้าต่างโปรแกรม
root.iconbitmap('1234.ico') #icon โปรแกรม

#ใส่ข้อความ
L1 = Label(root,text='Hello World!',bg="yellow",fg="red").pack()
L2 = Label(root,text='My name is Juthamas S.').pack()
L3 = Label(root,text='Room 2/1 No.000').pack(side='left')

#ตำแหน่งของวัตถุ
#.pack(side='left')

root.mainloop()

