# PROGRAM 19 : Interface of python with an SQL database:
# alter, update and select commands
from getpass import getpass

import mysql.connector as sqltor

db=sqltor.connect(user='root',passwd=getpass("MySQL password: "),database='classroom')
cursor=db.cursor()

def altertab():
         try:
           cursor.execute('''alter table STORE add discount integer''')
           print("Column Discount added")
         except:
           print("Column already exists")
           return

def update():
         try:
             cursor.execute('''update STORE set discount=sales/10''')
         except:
             print("Update Error Check if the column exists…")
             return
         db.commit()
         print("Column Discount updated")

def display():
         cursor.execute('''select * from STORE''')
         row = cursor.fetchall()
         print("%-5s%-12s%-12s%-12s%-12s%-7s%-10s%-10s"%
         ("Id","Name","Location","City","No.of Emp","Open Date", "Sales",
         "Discount"))

         for c in row:
                  print("%-5s%-12s%-12s%-12s%-12s%-12s%-10s%-10s"
%(c[0],c[1],c[2],c[3],c[4],c[5],c[6],c[7]))

while(1):
         print('''
                       Menu
                1.  Alter table
                2.  Update table
                3.  Display table
                4.  Exit''')
         ch=int(input('enter choice'))
         if (ch==1):
                  altertab()
         elif (ch==2):
                  update()
         elif (ch==3):
                  display()
         elif (ch==4):
                  break
         else:
                  print('invalid input')
db.close()
