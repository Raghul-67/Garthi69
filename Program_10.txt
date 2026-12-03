# PROGRAM 10 - Text File Statistics

def character(file):
         str=file.read()
         print("The number of characters are :",len(str))

def words(file):
         str=file.read()
         print("The number of words are :",len(str.split()))

def vowels(file):
     str=file.read()
     count=0
     for a in str:
          if a in "aeiouAEIOU":
               count=count+1
     print("The number of vowels are:",count)

def lines(file):
     str=file.read()
     print("The number of lines are:",str.count('\n'))

def digits(file):
     str=file.read()
     count=0
     for a in str:
          if a in "0123456789":
               count=count+1
     print("The number of digits are :",count)

def spcharacter(file):
     str=file.read()
     count=0
     for a in str:
          if not a.isalnum():
               count=count+1
     print("The number of special characters are :",count)

file = open("read.txt","r")
while(1):
         print('''      Menu
                1.  Count number of characters
                2.  Count number of words
                3.  Count number of vowels
                4.  Count number of lines
                5.  Count number of digits
                6.  Count number of special characters
                7.  Exit''')
         ch=int(input('enter choice'))
         if (ch==1):
                  file.seek(0,0)
                  character(file)
         elif (ch==2):
                  file.seek(0,0)

                  words(file)
         elif (ch==3):
                  file.seek(0,0)
                  vowels(file)
         elif (ch==4):
                  file.seek(0,0)
                  lines(file)
         elif (ch==5):
                  file.seek(0,0)
                  digits(file)
         elif (ch==6):
                  file.seek(0,0)
                  spcharacter(file)
         elif (ch==7):
                  file.close()
                  break
         else:
                  file.close()
                  print('invalid input')
