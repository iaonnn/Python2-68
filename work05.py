#Juthamas 1/1 No.000

#Function ฟังก์ชัน

"""
def ชื่อของฟังก์ชัน(ตัวแปร):
    สิ่งที่เราอยากใส่ไว้ในฟังก์ชัน
"""

"""print("Happy Birthday to you")
print("Happy Birthday to you")
print("Happy Birthday Happy Birthday")
print("Happy Birthday to you")

print("Happy Birthday to you")
print("Happy Birthday to you")
print("Happy Birthday Happy Birthday")
print("Happy Birthday to you")

print("Happy Birthday to you")
print("Happy Birthday to you")
print("Happy Birthday Happy Birthday")
print("Happy Birthday to you")

#ฟังก์ชันแบบไม่มีตัวแปร
def HBD():
    print("Happy Birthday to you")
    print("Happy Birthday to you")
    print("Happy Birthday Happy Birthday")
    print("Happy Birthday to you")

HBD()
HBD()
HBD()

#ฟังก์ชันแบบมีตัวแปร
#ตัวแปรตัวเดียว
def HBD(name):
    print("Happy Birthday to you")
    print("Happy Birthday to you")
    print(f"Happy Birthday Happy Birthday {name}")
    print("Happy Birthday to you")

HBD("Juthamas")
HBD("Poo")
"""

#ตัวแปรหลายตัว
def dbt(name,sur,room,no):
    print(f"My name is {name}")
    print(f"My surname is {sur}")
    print(f"My room is {room}")
    print(f"My No is {no}")

#dbt("Juthamas","Sa-ngeumrum","2/1","000")

w = input("What's your name :")
x = input("What's your surname :")
y = input("What's your room :")
z = input("What's your no :")

dbt(w,x,y,z)

