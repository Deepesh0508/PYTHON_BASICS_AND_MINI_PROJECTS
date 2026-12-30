import os
from random import *
import matplotlib.pyplot as plt
user=input("ENTER YOUR NAME   ").upper()
def prime ():
    i=0
    while i==0:
        a=input("enter odd or even  ")
        if a in 'oddOddODD':
            print('computer is Even')
            break
        elif a in 'EvenevenEVEN':
            print('computer is Odd')
            break
        else:
            print("enter correct value")
    i=i+1        
    b=int(input("enter the number less than 11  "))
    c=randint(0,10)
    print(c)
    sum=b+c
    print("sum=",sum)
    d=range(0,101,2)
    e=range(1,100,2)
    if sum in d:
        print("Even")
        if a in"EvenevenEVEN":
            g=input("Choose to Batting or Bowling  ")
            g.upper()
            if g=='BATTING'or g=='batting':
                score=0
                for i in range(0,1000):
                    n=int(input("enter your number  "))   #user batting
                    if n<11:
                        m=randint(0,10)                                                   
                                                                                
                        if m==n:
                            score=score+n**2
                            print("score=",score)
                        elif m==n+1 or m==n-1:
                            print(user," out")
                            print("Total Score=",score)
                            break    
                        else:
                            score=score+n
                            print("score",score)
                             
                       
                print("Bowling")               #user bowling
                scores=0
                for i in range(0,1000):
                   p=int(input("Enter number  "))
                   if p<11:
                       q=randint(1,10)
                       if p==q:
                           scores=scores+q**2
                           print("score=",scores)
                       elif p-1==q or p+1==q:
                           print("computer out")
                           print("total score=",scores)
                           break
                       else:
                           scores=scores+q
                           print("score=",scores)                      
                   else:
                        pass     
                if score>scores:
                    print("congratulations", user," won")
                elif score<scores:
                    print("sorry computer won")
                else:
                    print("nice play draw")    
            else:
                score=0
                for i in range(0,1000):                  #user bowling
                    p=int(input("Enter number  "))
                    if p<11:
                         q=randint(1,10)
                         if p==q:
                            score=score+q**2
                            print("score=",score)
                         elif p+1==q or p-1==q:
                             print("computer out")
                             print("Total score=",score)
                             break
                         else:
                             score=score+q
                             print("score=",score)                          
                    else:
                        pass    
                print(" Batting")             #user batting
                scores=0
                for z in range(0,1000):
                    n=int(input("enter your number  "))
                    if n<11:
                         m=randint(0,10)
                         print(m)
                         if m==n:
                            scores=scores+n**2
                            print("score=",scores)
                         elif m-1==n or m+1==n:
                             print(user," out")
                             print("score=",scores)
                             break
                         else:
                            scores=scores+n
                            print("score=",scores)
                    else:
                        pass   
                if scores>score:
                    print("congratulations", user," won")
                elif scores<score:
                    print("sorry computer won")
                else:
                    print("nice play draw")     
        else:
           f=randint(1,2)
           if f==1:
               print(" Bowling")                #user bowling
               score=0
               for i in range(0,1000):
                   p=int(input("Enter number  "))
                   if p<11:
                        q=randint(1,10)
                        if p==q:
                           score=score+q**2
                           print("score=",score)
                        elif p-1==q or p+1==q: 
                           print("computer out")
                           print("Total Score=",score)
                           break
                        else:
                            score=score+q
                            print("score=",score)
                   else:
                        pass    
               print("Batting")               #batting
               scores=0
               for z in range(0,1000):
                   n=int(input("enter your number  "))
                   if n<11:
                        m=randint(0,10)
                        if m==n:
                           scores=scores+n**2
                           print("score=",scores)
                        elif m-1==n or m+1==n :
                           print(user," out")
                           print("Total Score=",scores)
                           break
                        else:
                            scores=scores+n
                            print("score=",scores)
                   else:    
                        pass     
               if scores>score:
                    print("congratulations", user," won")
               elif scores<score:
                    print("sorry computer won")
               else:
                    print("nice play draw")     
           else:
                print("Batting")                    #batting
                score=0
                for z in range(0,1000):
                    n=int(input("enter your number  "))
                    if n<11:
                         m=randint(0,10)
                         if m==n:
                            score=score+n**2
                            print("score=",score)   
                         elif n-1==m or n+1==m:
                             print(user," out")
                             print("Total Score=",score)
                             break
                         else:
                             score=score+n
                             print("score=",score)
                    else:
                        pass    
                print("Bowling")
                scores=0
                for i in range(0,1000):
                    p=int(input("Enter number  "))
                    if p<11:
                        q=randint(1,10)
                        if p==q:
                            scores=scores+q**2
                            print( "Score=",scores)
                        elif p-1==q or p+1==q:
                            print("computer out")
                            print("Total Score=",scores)
                            break
                        else:
                            scores=scores+q
                            print("score=",scores)
                    else:
                             pass   
                if score>scores:
                    print("congratulations", user," won")
                elif score<scores:
                    print("sorry computer won")
                else:
                    print("nice play draw")         
    if sum in e:
        print("Odd")
        if a in"oddOddODD":
            j=input("Choose to Batting or Bowling\n")
            if  j=='BATTING'or j=='batting':
                  score=0
                  for i in range(0,1000):
                      n=int(input("enter your number  "))
                      if n<11:
                          m=randint(0,10)
                          print(m)                  
                          if m==n:
                                  score=score+n**2
                                  print( "Score=",score)
                          elif n-1==m or n+1==m:
                                  print(user," out")
                                  print("Total Score=",score)
                                  break
                          else:
                              score=score+n
                              print("score=",score)
                      else:
                           pass         
                  print("Bowling")
                  scores=0
                  for i in range(0,1000):
                      p=int(input("Enter number  "))
                      if p<11:
                          q=randint(1,10)
                          if p==q:
                             scores=scores+q**2
                             print( "Score=",scores)
                          elif q-1==p or q+1==p:
                              print("computer out")
                              print("Total Score=",scores)
                              break
                          else:
                              scores=scores+q
                              print("score=",scores)
                      else:
                        pass      
                  if score>scores:
                    print("congratulations", user," won")
                  elif score<scores:
                    print("sorry computer won")
                  else:
                    print("nice play draw")         
            else:
                score=0
                for i in range(0,1000):
                    p=int(input("Enter number  "))
                    if p<11:
                         q=randint(1,10)
                         if p==q:
                            score=score+q**2
                            print(" Score=",score)
                         elif q-1==p or q+1==p:
                             print("computer out")
                             print("Total Score=",score)
                             break
                         else:
                             score=score+q
                             print("score=",score)
                    else:
                        pass   
                print("Batting")
                scores=0
                for z in range(0,1000):
                    n=int(input("enter your number  "))
                    if n<11:
                         m=randint(0,10)
                         if m==n:
                            scores=scores+n**2
                            print("score=",scores)
                         elif m-1==n or m+1==n:
                             print(user," out")
                             print("Total Score=",scores)
                             break
                         else:
                             scores=scores+n
                             print("score=",scores)
                    else:
                        pass   
                if scores>score:
                    print("congratulations", user," won")
                elif scores<score:
                    print("sorry computer won")
                else:
                    print("nice play draw")        
        else:
           f=randint(1,2)
           if f==1:
               k=print("Bowling")
               score=0
               for i in range(0,1000):
                   p=int(input("Enter number   "))
                   if p<11:
                       q=randint(1,10)
                       if p==q:
                           score=score+q**2
                           print(" Score=",score)
                       elif p-1==q or p+1==q:
                           print("computer out")
                           print("Total Score=",score)
                           break
                       else:
                            score=score+q
                            print("score=",score)
                   else:
                        pass    
               l=print("Batting")
               scores=0
               for i in range(0,1000):
                   m=randint(0,10)
                   print(m)
                   n=int(input("enter your number  "))
                   if n<11:
                      if m==n:
                           scores=scores+n**2
                           print(" Score=",scores)
                      elif m-1==n or m+1==n:
                          print(user," out")
                          print("Total Score=",scores)
                          break
                      else:
                          scores=scores+n
                          print("score=",scores)
                   else:
                        pass     
               if scores>score:
                    print("congratulations", user," won")
               elif scores<score:
                    print("sorry computer won")
               else:
                    print("nice play draw")    
           else:
                print("Batting")
                score=0
                for i in range(0,1000):
                    n=int(input("enter your number  "))
                    if n<11:
                        m=randint(0,10)
                        print(m)
                        if m==n:
                            score=score+n**2
                            print(" Score=",score)
                        elif m-1==n or m+1==n:
                            print(user," out")
                            print("Total Score=",score)
                            break
                        else:
                            score=score+n
                            print("score=",score)
                    else:
                        pass    
                k=print("Bowling")
                scores=0
                for i in range(0,1000):
                    p=int(input("Enter number  "))
                    if p<11:
                         q=randint(1,10)
                         if p==q:
                            scores=scores+q**2
                            print(" Score=",scores)
                         elif p-1==q or p+1==q:
                             print("computer out")
                             print("Total Score=",scores)
                             break
                         else:
                             scores=scores+q
                             print("score=",scores)
                    else:
                         pass
                if score>scores:
                    print("congratulations", user," won")
                elif score<scores:
                    print("sorry computer won")
                else:
                    print("nice play, draw")     

###
def HANGMAN ():
    base_dir = os.path.dirname(__file__)
    file_path = os.path.join(base_dir, "WORDS.txt")
    print("YOU HAVE TOTALLY '6' CHANCES" )
    ctr=6
    fh=open(file_path,"rt")
    words=fh.read().split()
    fh.close()
    word=choice(words).upper()
    cword=word[:]
    no=len(word)
    print("YOU HAVE ",no,"LETTER WORD")
    string="_"
    string=string*no
    print(string)
    plt.ion()  # interactive mode
    fig, ax = plt.subplots(figsize=(6,4))
    ax.clear()
    ax.set_xlim(-3, 3)
    ax.set_ylim(-1, 7)
    ax.axis('off')
    # Stand
    ax.plot([0, 0], [0, 6])
    ax.plot([0, 2], [6, 6])
    ax.plot([2, 2], [6, 5])
    ax.plot([-1, 1], [0, 0])
    plt.pause(0.3)
    while ctr>0:
     letter=input(" A LETTER.......").upper()
     if letter in word:
         print(letter,"   is in the word")
         a=word.count(letter)
         if a>1:
           for i in range(a):
             index=word.index(letter)
             string=list(string)
             del string[index]
             string.insert(index,letter)
             word=list(word)
             del word[index]
             word.insert(index,"_")
         else:
             index=word.index(letter)
             string=list(string)
             del string[index]
             string.insert(index,letter)
             word=list(word)
             del word[index]
             word.insert(index,"_")
         c=""      
         for ch in string:
             c=c+ch
         print(c)
         if cword==c:
             print("congratulations ",user,"found")
             break    
     else:
            ctr=ctr-1
            if ctr<6:
               circle = plt.Circle((2, 4.5), 0.4, fill=False)
               ax.add_patch(circle)
            if ctr<5:
                ax.plot([2, 2], [4.1, 2.5])
            if ctr<4:
                ax.plot([2, 1.4], [3.8, 3.2])
            if ctr<3:
                ax.plot([2, 2.6], [3.8, 3.2])
            if ctr<2:
                ax.plot([2, 1.6], [2.5, 1.5])
            if ctr<1:
                ax.plot([2, 2.4], [2.5, 1.5])
            plt.pause(0.3)
            print(letter,"   is not in the word")
    else:
    
        print("the word iss........",cword)  
###
def Rock ():
    print("1:rock")
    print("2:scissor")
    print("3:paper")
    me=int(input("enter number\n"))
    if me > 3 or me < 1 :
        print("enter value between 1 and 3")
    else:    
        if me==1:
            print("rock")
        elif me==2:
            print("scissor")
        else:
            print("paper")
        comp=randint(2,4)
        if comp-1==1:
            print("rock")
        elif comp-1==2:
            print("scissor")
        else:
            print("paper")
        
        if comp==2 and me==2:
            print( user ,"is out")
        elif comp==3 and me==1:
            print("computer out")
        elif comp==3 and me==3:
            print( user ,"is out")
        elif comp==4 and me==2:
            print("computer out")
        elif comp==4 and me==1:
            print( user ,"is out")
        elif comp==2 and me==3:
            print("computer out")    
        else:
            print("draw")
###
def hilo():
    num=randint(1,100)
    ctr=0
    while True:
        ctr=ctr+1
        use=int(input("enter a number\n"))
        if num>use:
            print("higher")
        elif num<use:
            print("lower")
        elif num==use:
            print("congratulations",user,"found")
            print(user ," took",ctr," times to guess the number")
            break
###
def cricket():
    i=0
    while i==0:
        a=input("enter odd or even  ")
        if a in 'oddOddODD':
            print('computer is Even')
            break
        elif a in 'EvenevenEVEN':
            print('computer is Odd')
            break
        else:
            print("enter correct value")
    i=i+1        
    b=int(input("enter the number less than 11  "))
    c=randint(0,10)
    print(c)
    sum=b+c
    print("sum=",sum)
    d=range(0,101,2)
    e=range(1,100,2)
    if sum in d:
        print("Even")
        if a in"EvenevenEVEN":
            g=input("Choose to Batting or Bowling  ")
            g.upper()
            if g=='BATTING'or g=='batting':
                score=0
                for i in range(0,1000):
                    n=int(input("enter your number  "))
                    if n<11:
                        m=randint(0,10)                                                   
                        print(m)                                                        
                        if m!=n:
                            score=score+n
                            print("score=",score)
                        else:
                             print(user," out")
                             print("Total Score=",score)
                             break    
                print("Bowling")
                scores=0
                for i in range(0,1000):
                   p=int(input("Enter number  "))
                   if p<11:
                       q=randint(1,10)
                       if p!=q:
                           scores=scores+q
                           print("score=",scores)
                           if  scores>score:
                             print(user," out")
                             print("Total Score=",scores)
                             break
                       else :
                            print("computer out")
                            print("Total Score=",scores)
                            break
                   else:
                        pass     
                if score>scores:
                    print("congratulations",user," won")
                elif score<scores:
                    print("sorry computer won")
                else:
                    print("nice play draw")    
            else:
                score=0
                for i in range(0,1000):
                    p=int(input("Enter number  "))
                    if p<11:
                         q=randint(1,10)
                         if p!=q:
                            score=score+q
                            print("score=",score) 
                         else:
                            print("computer out")
                            print("Total score=",score)       
                            break
                    else:
                        pass    
                print(" Batting")
                scores=0
                for z in range(0,1000):
                    n=int(input("enter your number  "))
                    if n<11:
                         m=randint(0,10)
                         print(m)
                         if m!=n:
                            scores=scores+n
                            print("score=",scores)
                         else:
                            print(user," out")
                            break
                    else:
                        pass   
                if scores>score:
                    print("congratulations",user," won")
                elif scores<score:
                    print("sorry computer won")
                else:
                    print("nice play draw")     
        else:
           f=randint(1,2)
           if f==1:
               print(" Bowling")
               score=0
               for i in range(0,1000):
                   p=int(input("Enter number  "))
                   if p<11:
                        q=randint(1,10)
                        if p!=q:
                           score=score+q
                           print("score=",score)
                        else: 
                           print("computer out")
                           print("Total Score=",score)
                           break
                   else:
                        pass    
               print("Batting")
               scores=0
               for z in range(0,1000):
                   n=int(input("enter your number  "))
                   if n<11:
                        m=randint(0,10)
                        if m!=n:
                           scores=scores+n
                           print("score=",scores)
                        else :
                           print(user," out")
                           print("Total Score=",scores)
                           break
                   else:    
                        pass     
               if scores>score:
                    print("congratulations",user," won")
               elif scores<score:
                    print("sorry computer won")
               else:
                    print("nice play draw")     
           else:
                print("Batting")
                score=0
                for z in range(0,1000):
                    n=int(input("enter your number  "))
                    if n<11:
                         m=randint(0,10)
                         if m!=n:
                            score=score+n
                            print("score=",score)   
                         else:
                             print(user," out")
                             print("Total Score=",score)
                             break
                    else:
                        pass    
                print("Bowling")
                scores=0
                for i in range(0,1000):
                    p=int(input("Enter number  "))
                    if p<11:
                        q=randint(1,10)
                        if p!=q:
                            scores=scores+q
                            print( "Score=",scores)
                        else:
                            print("computer out")
                            print("Total Score=",scores)
                            break
                    else:
                             pass   
                if score>scores:
                    print("congratulations",user," won")
                elif score<scores:
                    print("sorry computer won")
                else:
                    print("nice play draw")         
    if sum in e:
        print("Odd")
        if a in"oddOddODD":
            j=input("Choose to Batting or Bowling\n")
            if  j=='BATTING'or j=='batting':
                  score=0
                  for i in range(0,1000):
                      n=int(input("enter your number  "))
                      if n<11:
                          m=randint(0,10)
                          print(m)                  
                          if m!=n:
                                  score=score+n
                                  print( "Score=",score)
                          else:
                                  print(user," out")
                                  print("Total Score=",score)
                                  break
                      else:
                           pass         
                  print("Bowling")
                  scores=0
                  for i in range(0,1000):
                      p=int(input("Enter number  "))
                      if p<11:
                          q=randint(1,10)
                          if p!=q:
                             scores=scores+q
                             print( "Score=",scores)
                          else:
                              print("computer out")
                              print("Total Score=",scores)
                              break
                      else:
                        pass      
                  if score>scores:
                    print("congratulations",user," won")
                  elif score<scores:
                    print("sorry computer won")
                  else:
                    print("nice play draw")         
            else:
                score=0
                for i in range(0,1000):
                    p=int(input("Enter number  "))
                    if p<11:
                         q=randint(1,10)
                         if p!=q:
                            score=score+q
                            print(" Score=",score)
                         else:
                             print("computer out")
                             print("Total Score=",score)
                             break
                    else:
                        pass   
                print("Batting")
                scores=0
                for z in range(0,1000):
                    n=int(input("enter your number  "))
                    if n<11:
                         m=randint(0,10)
                         if m!=n:
                            scores=scores+n
                            print("score=",scores)
                         else:
                             print(user," out")
                             print("Total Score=",scores)
                             break
                    else:
                        pass   
                if scores>score:
                    print("congratulations",user," won")
                elif scores<score:
                    print("sorry computer won")
                else:
                    print("nice play draw")        
        else:
           f=randint(1,2)
           if f==1:
               k=print("Bowling")
               score=0
               for i in range(0,1000):
                   p=int(input("Enter number   "))
                   if p<11:
                       q=randint(1,10)
                       if p!=q:
                           score=score+q
                           print(" Score=",score)
                       else:
                           print("computer out")
                           print("Total Score=",score)
                           break
                   else:
                        pass    
               l=print("Batting")
               scores=0
               for i in range(0,1000):
                   m=randint(0,10)
                   print(m)
                   n=int(input("enter your number  "))
                   if n<11:
                      if m!=n:
                           scores=scores+n
                           print(" Score=",scores)
                      else:
                          print(user," out")
                          print("Total Score=",scores)
                          break
                   else:
                        pass     
               if scores>score:
                    print("congratulations",user," won")
               elif scores<score:
                    print("sorry computer won")
               else:
                    print("nice play draw")    
           else:
                print("Batting")
                score=0
                for i in range(0,1000):
                    n=int(input("enter your number  "))
                    if n<11:
                        m=randint(0,10)
                        print(m)
                        if m!=n:
                            score=score+n
                            print(" Score=",score)
                        else:
                            print(user," out")
                            print("Total Score=",score)
                            break
                    else:
                        pass    
                k=print("Bowling")
                scores=0
                for i in range(0,1000):
                    p=int(input("Enter number  "))
                    if p<11:
                         q=randint(1,10)
                         if p!=q:
                            scores=scores+q
                            print(" Score=",scores)
                         else:
                             print("computer out")
                             print("Total Score=",scores)
                             break
                    else:
                         pass
                if score>scores:
                    print("congratulations",user," won")
                elif score<scores:
                    print("sorry computer won")
                else:
                    print("nice play, draw")     
###
def guess ():
    i=0
    while True:
        i=i+1
        a=input("enter the number between 1-100 OR TYPE 'EXIT' ").upper()
        b=randint(0,100)
        if a.isdigit():
            if b==int(a) :
                print(user," won")
                print('no of times played',i)
                break
            else:
               print(user,' lost, the number is ',b)
        elif a=="EXIT":
            print("THANK YOU", user,"IS EXITING FROM THIS GAME")
            break
        else:
            print("THANK YOU", user,"IS EXITING FROM THIS GAME")
            break        
###
def football():
        i=0
        while i==0:
            a=input("enter odd or even  ")
            if a in 'oddOddODD':
                print('computer is Even')
                break
            elif a in 'EvenevenEVEN':
                print('computer is Odd')
                break
            else:
                print("enter correct value")
        i=i+1        
        b=int(input("enter the number less than 11  "))
        c=randint(0,10)
        print(c)
        sum=b+c
        print("sum=",sum)
        d=range(0,101,2)
        e=range(1,100,2)
        if sum in d:
            print("Even")
            if a in"EvenevenEVEN":
                g=input("Choose to defend or play  ")
                g.upper()
                if g=='DEFEND'or g=='defend':
                    goal=0
                    for i in range(0,1000):
                        n=int(input("enter your number  "))#first defend
                        if n<11:
                            m=randint(0,10)                                                   
                            print(m)                                                       
                            if n==m:
                                goal=goal+1
                                print("goal=",goal)
                            elif n-1==m or n+1==m:
                                 print("computer out")
                                 print("Total goal=",goal)
                                 break
                            else:
                                pass
                    print("play")#play
                    goals=0
                    for i in range(0,1000):
                       p=int(input("Enter number  "))
                       if p<11:
                           q=randint(1,10)
                           print(q)
                           if p==q:
                               goals=goals+1
                               print("goal=",goals)
                           elif  q-1==p or q+1==p:
                               print("user out")
                               print("Total goals=",goals)
                               break
                           else :
                                pass
                       else:
                            pass     
                    if goal>goals:
                        print("congratulations",user,"won")
                    elif goal<goals:
                        print("sorry computer won")
                    else:
                        print("nice play draw")    
                else:
                    goal=0
                    for i in range(0,1000):
                        p=int(input("Enter number  "))#first play
                        if p<11:
                             q=randint(1,10)
                             print(q)
                             if p==q:
                                goal=goal+1
                                print("goal=",goal) 
                             elif q+1==p or q-1==p:
                                print(user," out")
                                print("Total goals=",goal)       
                                break
                             else:
                                pass
                        else:
                            pass    
                    print("defend")     #defend
                    goals=0
                    for z in range(0,1000):
                        n=int(input("enter your number  "))
                        if n<11:
                             m=randint(0,10)
                             print(m)
                             if m==n:
                                 goals=goals+1
                                 print("goal=",goals)
                             elif n-1==m or n+1==m:
                                print("computer out")
                                break
                             else:
                                pass
                        else:
                            pass   
                    if goals>goal:
                        print("congratulations",user,"won")
                    elif goals<goal:
                        print("sorry computer won")
                    else:
                        print("nice play draw")     
            else:
               f=randint(1,2)                       # play
               if f==1:
                   print("play")
                   goal=0
                   for i in range(0,1000):
                       p=int(input("Enter number  "))
                       if p<11:
                            q=randint(1,10)
                            print(q)
                            if p==q:
                               goal=goal+1
                               print("goal=",goal)
                            elif q-1==p or q+1==p: 
                               print(user," out")
                               print("Total goals=",goal)
                               break
                            else:
                                pass
                       else:
                            pass    
                   print("defend")                                             #defend
                   goals=0
                   for z in range(0,1000):
                       n=int(input("enter your number  "))
                       if n<11:
                            m=randint(0,10)
                            print(m)
                            if m==n:
                               goals=goals+1
                               print("goal=",goals)
                            elif n-1==m or n+1==m :
                               print("computer out")
                               print("Total goal=",goals)
                               break
                            else:
                                pass
                       else:    
                            pass     
                   if goal>goals:
                        print("congratulations",user,"won")
                   elif goal<goals:
                        print("sorry computer won")
                   else:
                        print("nice play draw")     
               else:
                    print("play")                          #play
                    score=0
                    for z in range(0,1000):
                        n=int(input("enter your number  "))
                        if n<11:
                             m=randint(0,10)
                             print(m)
                             if m==n:
                                score=score+1
                                print("goal=",score)   
                             elif m-1==n or m+1==n:
                                 print(user ,"out")
                                 print("Total goals=",score)
                                 break
                             else:
                                pass
                        else:
                            pass    
                    print("defend")                    #defend
                    scores=0
                    for i in range(0,1000):
                        p=int(input("Enter number  "))
                        if p<11:
                            q=randint(1,10)
                            print(q)
                            if p==q:
                                scores=scores+1
                                print( "goal=",scores)
                            elif p-1==q or p+1==q:
                                print("computer out")
                                print("Total goals=",scores)
                                break
                            else:
                                pass
                        else:
                            pass   
                    if score>scores:
                        print("congratulations",user,"won")
                    elif score<scores:
                        print("sorry computer won")
                    else:
                        print("nice play draw")         
        if sum in e:
            print("Odd")
            if a in"oddOddODD":
                j=input("Choose to defend or play  ")
                if  j=='PLAY'or j=='play':
                      score=0                                                       #play
                      for i in range(0,1000):
                          n=int(input("enter your number  "))
                          if n<11:
                              m=randint(0,10)
                              print(m)                  
                              if m==n:
                                      score=score+1
                                      print( "goal=",score)
                              elif m-1==n or m+1==n:
                                      print(user," out")
                                      print("Total goals=",score)
                                      break
                          else:
                               pass         
                      print("defend")                                           #defend
                      scores=0
                      for i in range(0,1000):
                          p=int(input("Enter number  "))
                          if p<11:
                              q=randint(1,10)
                              print(q)
                              if p==q:
                                 scores=scores+1
                                 print( "goal=",scores)
                              elif p-1==q or p+1==q:
                                  print("computer out")
                                  print("Total goals=",scores)
                                  break
                              else:
                                  pass 
                          else:
                            pass      
                      if score>scores:
                        print("congratulations",user,"won")
                      elif score<scores:
                        print("sorry computer won")
                      else:
                        print("nice play draw")         
                else:
                    score=0
                    for i in range(0,1000):
                        p=int(input("Enter number  "))          #defend
                        if p<11:
                             q=randint(1,10)
                             print(q)
                             if p==q:
                                score=score+1
                                print(" goal=",score)
                             elif p-1==q or p+1==q:
                                 print("computer out")
                                 print("Total goals=",score)
                                 break
                             else:
                                 pass
                        else:
                            pass   
                    print("play")                                                        #play
                    scores=0
                    for z in range(0,1000):
                        n=int(input("enter your number  "))
                        if n<11:
                             m=randint(0,10)
                             print(m)
                             if m==n:
                                 scores=scores+1
                                 print("goal=",scores)
                             elif m-1==n or m+1==n:
                                 print(user," out")
                                 print("Total goals=",scores)
                                 break
                             else:
                                 pass
                        else:
                            pass   
                    if scores>score:
                        print("congratulations",user,"won")
                    elif scores<score:
                        print("sorry computer won")
                    else:
                        print("nice play draw")        
            else:
               f=randint(1,2)
               if f==1:
                   k=print("defend")                                    #defend
                   score=0
                   for i in range(0,1000):
                       p=int(input("Enter number   "))
                       if p<11:
                           q=randint(1,10)
                           print(q)
                           if p==q:
                               score=score+1
                               print(" goal=",score)
                           elif p-1==q or p+1==q:
                               print("computer out")
                               print("Total Score=",score)
                               break
                           else:
                                pass
                       else:
                            pass    
                   l=print("play")                               #play
                   scores=0
                   for i in range(0,1000):
                       m=randint(0,10)
                       print(m)
                       n=int(input("enter your number  "))
                       if n<11:
                          if m==n:
                               scores=scores+1
                               print(" goal=",scores)
                          elif m-1==n or m+1==n:
                              print(user," out")
                              print("Total goals=",scores)
                              break
                          else:
                              pass
                       else:
                            pass     
                   if scores>score:
                        print("congratulations",user,"won")
                   elif scores<score:
                        print("sorry computer won")
                   else:
                        print("nice play draw")    
               else:
                    print("play")
                    score=0
                    for i in range(0,1000):
                        n=int(input("enter your number  "))
                        if n<11:
                            m=randint(0,10)
                            print(m)
                            if m==n:
                                score=score+1
                                print(" goal=",score)
                            elif m-1==n or m+1==n:
                                print(user ,"out")
                                print("Total goals=",score)
                                break
                            else:
                                pass
                        else:
                            pass    
                    k=print("defend")
                    scores=0
                    for i in range(0,1000):
                        p=int(input("Enter number  "))
                        if p<11:
                             q=randint(1,10)
                             print(q)
                             if p==q:
                                scores=scores+1
                                print(" goal=",scores)
                             elif p-1==q or p+1==q:
                                 print("computer out")
                                 print("Total goals=",scores)
                                 break
                             else:
                                 pass
                        else:
                             pass
                    if score>scores:
                        print("congratulations",user,"won")
                    elif score<scores:
                        print("sorry computer won")
                    else:
                        print("nice play, draw")     

            i=i+1

while True:
    print("""GAME 1: HANG MAN
GAME 2: FOOT BALL
GAME 3: PRIME OR COMPOSITE
GAME 4: HAND CRICKET
GAME 5: HIGHER OR LOWER
GAME 6: GUESSING
GAME 7: ROCK PAPER SCISSSORS
""")
    like=int(input("ENTER A NUMBER "))
    if like ==1:
        HANGMAN()
    elif like ==2:
        football()      
    elif like ==3:
        prime()      
    elif like ==4:
        cricket()       
    elif like ==5:
        hilo()
    elif like ==6:
        guess()
    elif like ==7:
        Rock()
    io=input("DO U WANT TO CONTINUE ANY OTHER GAME YES/NO ??  ").upper()
    if io == "NO":
       break
    
