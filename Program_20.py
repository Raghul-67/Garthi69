# PROGRAM 20 - Interface of python with an SQL database: max(), upper() functions

from getpass import getpass

import mysql.connector as sqltor
db=sqltor.connect(user='root',passwd=getpass("MySQL password: "),database='classroom')
cursor=db.cursor()

def max_sales():
   cursor.execute('''select max(sales) from STORE''')
   row = cursor.fetchone()
   print("Maximum Sales of Stores:",row[0])

def storename():
   cursor.execute('''select upper(name) from STORE''')
   row = cursor.fetchall()
   print("STORE NAME")
   for a in row:
      print(a[0])

while(1):
   print('''
                   Menu
           1.  Maximum Sales
           2.  Store Name in uppercase
           3.  Exit''')
   ch=int(input('enter choice'))
   if (ch==1):
       max_sales()
   elif (ch==2):
       storename()
   elif (ch==3):
       break
   else:
       print('invalid input')
db.close()
