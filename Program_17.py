#Program 17 - Interface of python with an SQL database:
# create and desc commands
from getpass import getpass

import mysql.connector as sqltor

db=sqltor.connect(user='root',passwd=getpass("MySQL password: "),database='classroom')
cursor=db.cursor()

def create():
   cursor.execute('''CREATE TABLE STORE
   (Storeid char(5) Primary Key,
   Name varchar(20),
   Location varchar(20),
   City varchar(15),
   NoofEmp int,
   Dateofopen date,
   Sales int)''')

def dispstruct():
   cursor.execute('''describe STORE''')
   row = cursor.fetchall()
   print("%-12s%-12s%-12s%-12s%-12s%-12s" %
   ("Column","Datatype","Null","Key","Default","Extra"))
   for c in row:
       print("%-12s%-12s%-12s%-12s%-12s%-12s"
%(c[0],c[1],c[2],c[3],c[4],c[5]))


while(1):
   print('''
                   Menu
           1.  Create table
           2.  Display structure
           3.  Exit''')
   ch=int(input('enter choice'))
   if (ch==1):
       create()
       print("Table Created…")
   elif (ch==2):
       dispstruct()
   elif (ch==3):
       break
   else:
       print('invalid input')
db.close()
