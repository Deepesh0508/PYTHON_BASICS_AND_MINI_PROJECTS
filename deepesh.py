#armstrong number
"""
num=int(input("enter a number"))
cnum=num
a = len(str(num))
sum=0
while num:
    sum=sum+(num%10)**a
    num=num//10
if cnum==sum:
    print("its a armstrong number")
else:
    print("its not a armstrong number")
"""
#PALINDROME
'''def palindrome():
    a=input("enter a string    ")
    b=a[::-1]
    if a==b:
        print("it is palindrome")
    else:
        print("no")
palindrome()
'''

#prime or composite
"""
num=int(input("enter a number"))
for i in range(2,num):
    if num%i==0:
        print("composite")
        break
else:
    print("prime")
"""
#factorial
"""
num=int(input("enter a number"))
f=1
for i in range (1,num+1):
    f=f*i
print(f)
"""
# reversing a number
"""
num=int(input("enter a number"))
cnum=num
revnum=0
while num:
    revnum=revnum*10+num%10
    num=num//10
if revnum== cnum:
    print("palindrome")
else:
     print("not palindrome")
"""     
#fibonacci
"""
num=int(input("enter number"))
a=0
b=1
print (a,b,end=' ')
for i in range (num):
    c=a+b
    a,b=b,c
    print(c,end=" ")
"""
#difference b/w pass and continue
"""
msg="hello"
temp=""
for i in range(len(msg)):
    if i%2==1:
        pass         # change this line to continue and predict the output
        print("god")
    else:
        temp=temp+msg[i]
print(temp)        
"""
# programmes to practice
"""
k=int(input("enter least no of numbers to multiply"))
l=[58,89,35,79,47,789]
l.sort()
a=l[0:k]
prod=1
for i in a:
    prod=prod*i
print(prod)"""
# producing 4300 digits 
"""n=pow(12,3984)
d={}
for ch in str(n):
    if int(ch) in d:
        d[int(ch)]=d[int(ch)]+1
    else:
        d[int(ch)]=1  
print(d)
print(sum(d.values()))"""
# importing all kewords
"""import keyword
print(keyword.kwlist) 
#['False', 'None', 'True', 'and', 'as', 'assert',
'async', 'await', 'break', 'class', 'continue', 'def', 'del', 'elif', 'else',
'except', 'finally', 'for', 'from', 'global', 'if', 'import', 'in', 'is', 'lambda',
'nonlocal', 'not', 'or', 'pass', 'raise', 'return',
'try', 'while', 'with', 'yield']
"""
# sql connectivity
"""
import mysql.connector
def addanddisplay():
    conn=mysql.connector.connect(
        host="localhost",password="",user="root",database="revision")
    crsr=conn.cursor()
    n=int(input("enter how many records"))
    crsr.execute("create database  if not exists revision")
    crsr.execute("use revision")
    crsr.execute("create table if not exists data (itemno integer primary key,itemname varchar(25),price numeric(12,2),qty integer)")
    for i in range (n):
        itemno=int(input("enter itemno"))
        itemname=input("enter item name")
        price=float(input("enter price"))
        qty=int(input("enter quantity"))
        crsr.execute("insert into data values({},'{}',{},{})".format(itemno,itemname,price,qty)) 
    conn.commit()
    crsr.execute("select* from data")
    print(crsr.fetchall())
    crsr.fetchone()
addanddisplay()
"""
"""
import pickle
def CREATE():
    fh=open("studen.dat","wb")
    n=int(input("ENTER HOW MANY RECORDS  "))
    for i in range (n):
        NO=int(input("ENTER EXAM NUMBER  "))
        NAME=input("ENTER NAME  ")
        MARKS=int(input("ENTER MARKS  "))
        data=[NO,NAME,MARKS]
        pickle.dump(data,fh)
    fh.flush()
    fh.close()
def READ ():
    fh=open("studen.dat","rb")
    while True:
        try:
            data=pickle.load(fh)
            if data[2]>80:
                print(data)
        except EOFError:
            fh.close()
            break
CREATE()
READ()
"""
'''
import csv
def CREATE():
    fh=open("student.csv","wt",newline='')
    wp=csv.writer(fh)
    n=int(input("ENTER HOW MANY RECORDS  "))
    for i in range (n):
        exno=int(input("ENTER EXAM NO  "))
        name= input("ENTER NAME  ")
        marks=int(input('ENTER MARKS  '))
        data=[exno,name,marks]
        wp.writerow(data)
    fh.close()
CREATE()
def READ():
    fh=open("Student.csv","rt",newline='')
    rp=csv.reader(fh)
    for data in rp:
        if int(data[2])>80:
            print(data)
    fh.close()
READ()    
'''    
"""
num=[3,25,13,6,35,8,14,45]
for i in range(len(num)-1):
    if num[i]%5 == 0:
        a= num.pop(i)
        num.insert(i-1,a)
print(num)
"""
"""
def checkval():
    x = int(input("Enter a number"))
    if x % 2 == 0:
        print (x,"is even")
    elif x<0:
        print (x,"should be positive")
    else:
        print (x,"is odd")
checkval()
"""

