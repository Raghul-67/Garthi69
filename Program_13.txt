# PROGRAM 13 : CSV file handling - Write and Display function

import csv
def add_rec():
    f=open("device.csv",'a',newline='')
    obj=csv.writer(f)
    pid=int(input("Enter product id:"))
    pname=input("Enter Device name :")
    price=int(input("Enter price:"))
    data=[pid,pname,price]
    obj.writerow(data)
    f.close()

def show():
    f=open('device.csv','r')
    data=csv.reader(f)
    c=0
    for a in data:
        if int(a[2])<1000:
            c=c+1
            print(a)
    f.close()
    print(c,"devices with price <1000")

def display():
    f=open('device.csv','r')
    data=csv.reader(f)
    for a in data:
        print(a)
    f.close()


while True:
    print('''
                Device Menu
                ====== ====
                1. Add device
                2. Show price<1000
                3. Display
                4. Exit
                  Enter choice :''',end='')
    ch=int(input())
    if ch==1:
        add_rec()
    elif ch==2:
        show()
    elif ch==3:
        display()
    elif ch==4:
        break
    else:
        print("Invalid choice, try again")
