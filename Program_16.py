# PROGRAM 16 - Stack as a list

s = []
def push():
    b_ID=int(input('enter book no.'))
    b_NAME=input('enter book name:')
    b_PRICE=float(input('enter price:'))
    data=b_ID,b_NAME,b_PRICE
    s.append(data)
    print("Book added to stack")

def pop():
    if len(s)==0:
        print('Underflow -Stack is empty')
    else:
        dn = s.pop()
        print("Popped :",dn)

def peek():
    if len(s)==0:
        print('Stack is empty')
    else:
        print("Top most element:",s[-1])

def disp():
    if len(s)==0:
        print('Stack is empty')
    else:
        for i in range(len(s)-1,-1,-1):
            print("Book Id :",s[i][0])
            print("Book Name :",s[i][1])
            print("Book Price :",s[i][2])

while(1):
    print('''
                Menu
                1.  Push
                2.  Pop
                3.  Peek
                4.  Display
                5.  Exit''')
    ch=int(input('enter choice'))
    if ch==1:
        push()
    elif ch==2:
        pop()
    elif ch==3:
        peek()
    elif ch==4:
        disp()
    elif ch==5:
        break
    else:
        print('invalid input')
