# PROGRAM 12 - Binary file handling - append, update, delete, display

import pickle

def readfile():
    file=open("travel.dat",'rb')
    while 1:
        try:
            data = pickle.load(file)
            print(data)
        except EOFError :
            print("End of file")
            break
    file.close()

def appendfile():
    file=open("travel.dat",'ab')
    trid = int(input("Enter the travel id :"))
    froms = input("Enter the starting point :")
    to = input("Enter the destination ")
    data = [trid,froms,to]
    pickle.dump(data,file)
    file.close()

def delfile():
    file=open("travel.dat",'rb')
    tid = int(input("Enter the travel id to delete :"))
    flag=0
    records=[]
    while 1:
        try:
            data = pickle.load(file)
            if data[0]!=tid:
                records.append(data)
            else :
                flag=1
                print("Existing data",data)
                print("Deleted successfully ...")
        except EOFError :
            break
    file.close()
    if flag==0:
        print("Sorry no such travel id")
        return
    file=open("travel.dat",'wb')
    for a in records:
        pickle.dump(a,file)
    file.close()

def upfile():
    file=open("travel.dat",'rb')
    tid = int(input("Enter the travel id to update :"))
    flag = 0
    records=[]

    while 1:
        try:
            data = pickle.load(file)
            if data[0]==tid :
                print("Existing data",data)
                flag = 1
                data[1] = input("Enter the new starting point: ")
                data[2] = input("Enter the new destination :")
            records.append(data)
        except EOFError :
            break
    file.close()

    if flag==0:
        print("Sorry no such travel id")
        return
    file=open("travel.dat",'wb')
    for a in records:
        pickle.dump(a,file)
    file.close()

while 1:
    print('''
            Menu
    1.   Append data
    2.   Delete a record
    3.   Update a record
    4.   Display the file
    5.   Exit''')
    ch=int(input('enter choice : '))
    if ch==1:
        appendfile()
    elif ch==2:
        delfile()
    elif ch==3:
        upfile()
    elif ch==4:
        readfile()
    elif (ch==5):
        break
    else:
        print('invalid input')
