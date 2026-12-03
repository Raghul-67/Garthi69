# PROGRAM 18 - Interface of python with an SQL database:
# create, desc, insert and select commands
from getpass import getpass

import mysql.connector as sqltor

db=sqltor.connect(user='root',passwd=getpass("MySQL password: "),database='classroom')
cursor=db.cursor()

def show():
   cursor.execute('''select * from STORE''')
   row = cursor.fetchall()
   print("%-5s%-12s%-12s%-12s%-12s%-12s%-10s" %
   ("Id","Name","Location","City","No.of Emp","Open Date","Sales"))
   for c in row:
       print("%-5s%-12s%-12s%-12s%-12s%-12s%- 10s" %
             (c[0],c[1],c[2],c[3],c[4],c[5],c[6]))


def insert():
   try:
       a=input('Enter storeid: ')
       b=input('Enter name : ')
       c=input('Enter Location :')
       d=input('Enter City : ')
       e=int(input('Enter NoofEmp : '))
       f= input("Enter the date of opening (yyyy-mm-dd):")
       g = int(input('Enter sales : '))
       qy='''INSERT INTO STORE VALUES ("%s","%s","%s","%s",%s,
       "%s",%s)'''%(a,b,c,d,e,f,g)
       cursor.execute(qy)
       db.commit()
   except:
       print("Error")

while(1):
   print('''
                   Menu
           1.  Insert Records
           2.  Display records
           3.  Exit''')
   ch=int(input('enter choice'))
   if (ch==1):
       insert()
   elif (ch==2):
       show()
   elif (ch==3):
       break
   else:
       print('invalid input')
db.close()
