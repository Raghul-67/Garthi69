# PROGRAM 11 : Binary file handling - read, write and search

import pickle
def writefile():
    f=open("student.dat",'ab')
    n=int(input("Enter no. of students:"))
    for a in range(n):
        admno = int(input("Enter the admission number :"))
        name = input("Enter the name of student :")
        age = int(input("Enter the age of student "))
        data = [admno,name,age]
        pickle.dump(data,f)
    f.close()

def readfile():
    f=open("student.dat",'rb')
    try:
        while 1:
            data = pickle.load(f)
            print(data)
    except EOFError :
        f.close()

def above():
    f=open("student.dat",'rb')
    cutoff = int(input("Enter the cut off age :"))
    try:
        while 1:
            data = pickle.load(f)
            if data[2]>=cutoff :
                print(data)
    except EOFError :
        f.close()

def search():
    f=open("student.dat",'rb')
    admno = int(input("Enter the admission number :"))
    try:
        while 1:
            data = pickle.load(f)
            if(data[0]==admno):
                print(data)
                break
    except EOFError :
        print("No such admission number")
    f.close()

while 1:
    print('''
                   Menu
        1. Write binary file
        2. Read binary file
        3. Above given age
        4. Search by admission number
        5. Exit''')
    ch=int(input('Enter choice : '))
    if ch==1:
        writefile()
    elif ch==2:
        readfile()
    elif ch==3:
        above()
    elif ch==4:
        search()
    elif ch==5:
        break
    else:
        print('invalid input')
