#Program 14 : CSV file to store and read user name and password
note='''Note : Passwords must be at least 6 characters in length.
It should contain minimum of 1 lower case letter [a-z],
1 upper case letter [A-Z], 1 numeric character [0-9] and
1 special character'''

import csv

def checkuser(user):
    try:
        with open("user.csv",'r') as f:
            obj=csv.reader(f)
            for a in obj:
                if user==a[0]:
                    print("User already exist. Try again")
                    return 0
    except FileNotFoundError:
        pass
    return 1

def showuser(user):
    try:
        with open("user.csv",'r') as f:
            obj=csv.reader(f)
            for a in obj:
                if user==a[0]:
                    print("Username :",a[0],"\nPassword:",a[1])
                    return
    except FileNotFoundError:
        pass
    print("User does not exist.")

def checkpass(pw):
    uc=lc=num=sp=False
    if len(pw)<6:
        print("Password too short. Try again")
        return 0
    for a in pw:
        if a.isspace():
            print("Password should not have space.")
            return 0
        if a.islower():
            lc=True
        if a.isupper():
            uc=True
        if a.isdigit():
            num=True
        if not a.isalnum():
            sp=True
    if lc and uc and num and sp:
        return 1
    else:
         print("Invalid password. Try again")
         return 0

def adduser():
    name=input("Enter user name:")
    flag=checkuser(name)
    if flag==1:
        f=open("user.csv",'a',newline='')
        obj=csv.writer(f)
        print(note)
        while True:
            password=input("Enter password :")
            s=checkpass(password)
            if s==0:
                continue
            else:
                print("Valid password")
                break
        data=[name,password]
        obj.writerow(data)
        print("User added")
        f.close()

#main
while True:
    print('''
            User Login
            1.  Add user
            2.  Show user
            3.  Exit
            Enter your choice''',end=' ')
    choice=int(input())
    if choice==1:
        adduser()
    elif choice==2:
        name=input("Enter username:")
        showuser(name)
    elif choice==3:
        break
    else:
        print("Invalid choice, Try again")
