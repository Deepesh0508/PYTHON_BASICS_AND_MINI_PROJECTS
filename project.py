gamename=int(input(" choice 1 = football\n choice2 = cricket \n select anyone \n"))
from random import *
def football():        
        i=0
        while i==0:
            a=input("enter odd or even  ")
            if a.upper() == 'ODD':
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
            if a.upper() == "EVEN":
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
                    crsr.execute("update games set Cpoints={},Upoints={} where sno={}".format(goals,goal,ft))    
                    if goal>goals:
                        print("congratulations you won")
                        crsr.execute("update games set status='USERWON' where sno={}".format(ft))
                    elif goal<goals:
                        print("sorry computer won")
                        crsr.execute("update games set status='COMPUTERWON' where sno={}".format(ft))
                    else:
                        print("nice play draw")
                        STATUS="DRAW"
                        crsr.execute("update games set status='DRAW' where sno={}".format(ft)) 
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
                                print("user out")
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
                    crsr.execute("update games set Cpoints={},Upoints={} where sno={}".format(goal,goals,ft))    
                    if goals>goal:
                        print("congratulations you won")
                        crsr.execute("update games set status='USERWON' where sno={}".format(ft))
                    elif goals<goal:
                        print("sorry computer won")                        
                        crsr.execute("update games set status='COMPUTERWON' where sno={}".format(ft))
                    else:
                        print("nice play draw")                        
                        crsr.execute("update games set status='DRAW' where sno={}".format(ft))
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
                               print("user out")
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
                   crsr.execute("update games set Cpoints={},Upoints={} where sno={}".format(goals,goal,ft))     
                   if goal>goals:
                        print("congratulations you won")
                        crsr.execute("update games set status='USERWON' where sno={}".format(ft))
                   elif goal<goals:
                        print("sorry computer won")
                        STATUS="COMPUTERWON"
                        crsr.execute("update games set status='COMPUTERWON' where sno={}".format(ft))
                   else:
                        print("nice play draw")
                        STATUS="DRAW"
                        crsr.execute("update games set status='DRAW' where sno={}".format(ft))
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
                                 print("user out")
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
                    crsr.execute("update games set Cpoints={},Upoints={} where sno={}".format(scores,score,ft))    
                    if score>scores:
                        print("congratulations you won")
                        crsr.execute("update games set status='USERWON' where sno={}".format(ft))
                    elif score<scores:
                        print("sorry computer won")
                        crsr.execute("update games set status='COMPUTERWON' where sno={}".format(ft))
                    else:
                        print("nice play draw")
                        crsr.execute("update games set status='DRAW' where sno={}".format(ft))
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
                                      print("user out")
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
                      crsr.execute("update games set Cpoints={},Upoints={} where sno={}".format(scores,score,ft))  
                      if score>scores:
                        print("congratulations you won")
                        crsr.execute("update games set status='USERWON' where sno={}".format(ft))
                      elif score<scores:
                        print("sorry computer won")
                        crsr.execute("update games set status='COMPUTERWON' where sno={}".format(ft))
                      else:
                        print("nice play draw")
                        crsr.execute("update games set status='DRAW' where sno={}".format(ft))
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
                                 print("user out")
                                 print("Total goals=",scores)
                                 break
                             else:
                                 pass
                        else:
                            pass
                    crsr.execute("update games set Cpoints={},Upoints={} where sno={}".format(score,scores,ft))    
                    if scores>score:
                        print("congratulations you won")
                        crsr.execute("update games set status='USERWON' where sno={}".format(ft))
                    elif scores<score:
                        print("sorry computer won")
                        crsr.execute("update games set status='COMPUTERWON' where sno={}".format(ft))
                    else:
                        print("nice play draw")
                        crsr.execute("update games set status= 'DRAW' where sno={}".format(ft))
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
                              print("user out")
                              print("Total goals=",scores)
                              break
                          else:
                              pass
                       else:
                            pass
                   crsr.execute("update games set Cpoints={},Upoints={} where sno={}".format(score,scores,ft))
                   if scores>score:
                        print("congratulations you won")
                        crsr.execute("update games set status='USERWON' where sno={}".format(ft))                   
                   elif scores<score:
                        print("sorry computer won")
                        crsr.execute("update games set status='COMPUTERWON' where sno={}".format(ft))
                   else:
                        print("nice play draw")
                        crsr.execute("update games set status='DRAW' where sno={}".format(ft))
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
                                print("user out")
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
                    crsr.execute("update games set Cpoints={},Upoints={} where sno={}".format(scores,score,ft))
                    if score>scores:
                        print("congratulations you won")
                        crsr.execute("update games set status='USERWON' where sno={}".format(ft))
                    elif score<scores:
                        print("sorry computer won")
                        crsr.execute("update games set status='COMPUTERWON' where sno={}".format(ft))
                    else:
                        print("nice play, draw")
                        crsr.execute("update games set status= 'DRAW' where sno={}".format(ft))
from random import *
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
                             print("user out")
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
                                   print("user out")
                                   print("Total Score=",scores)
                                   break
                       else :
                            print("computer out")
                            print("Total Score=",scores)
                            break
                   else:
                        pass
                crsr.execute("update games set Cpoints={},Upoints={} where sno={}".format(scores,score,Ct))
                if score>scores:
                    print("congratulations you won")
                    crsr.execute("update games set status= 'USERWON' where sno={}".format(Ct))
                elif score<scores:
                    print("sorry computer won")
                    crsr.execute("update games set status= 'COMPUTERWON' where sno={}".format(Ct))
                else:
                    print("nice play draw")
                    crsr.execute("update games set status= 'DRAW' where sno={}".format(Ct))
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
                            print("user out")
                            break
                    else:
                        pass
                crsr.execute("update games set Cpoints={},Upoints={} where sno={}".format(score,scores,Ct))
                if scores>score:
                    print("congratulations you won")
                    crsr.execute("update games set status= 'USERWON' where sno={}".format(Ct))
                elif scores<score:
                    print("sorry computer won")
                    crsr.execute("update games set status= 'COMPUTERWON' where sno={}".format(Ct))
                else:
                    print("nice play draw")
                    crsr.execute("update games set status= 'DRAW' where sno={}".format(Ct))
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
                           print("user out")
                           print("Total Score=",scores)
                           break
                   else:    
                        pass
               crsr.execute("update games set Cpoints={},Upoints={} where sno={}".format(score,scores,Ct))
               if scores>score:
                    print("congratulations you won")
                    crsr.execute("update games set status= 'USERWON' where sno={}".format(Ct))
               elif scores<score:
                    print("sorry computer won")
                    crsr.execute("update games set status= 'COMPUTERWON' where sno={}".format(Ct))
               else:
                    print("nice play draw")
                    crsr.execute("update games set status= 'DRAW' where sno={}".format(Ct))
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
                             print("user out")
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
                crsr.execute("update games set Cpoints={},Upoints={} where sno={}".format(scores,score,Ct))       
                if score>scores:
                    print("congratulations you won")
                    crsr.execute("update games set status= 'USERWON' where sno={}".format(Ct))
                elif score<scores:
                    print("sorry computer won")
                    crsr.execute("update games set status= 'COMPUTERWON' where sno={}".format(Ct))
                else:
                    print("nice play draw")
                    crsr.execute("update games set status= 'DRAW' where sno={}".format(Ct))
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
                                  print("user out")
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
                  crsr.execute("update games set Cpoints={},Upoints={} where sno={}".format(scores,score,Ct))
                  if score>scores:
                    print("congratulations you won")
                    crsr.execute("update games set status= 'USERWON' where sno={}".format(Ct))
                  elif score<scores:
                    print("sorry computer won")
                    crsr.execute("update games set status= 'COMPUTERWON' where sno={}".format(Ct))

                  else:
                    print("nice play draw")
                    crsr.execute("update games set status= 'DRAW' where sno={}".format(Ct))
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
                             print("user out")
                             print("Total Score=",scores)
                             break
                    else:
                        pass
                crsr.execute("update games set Cpoints={},Upoints={} where sno={}".format(score,scores,Ct))
                if scores>score:
                    print("congratulations you won")
                    crsr.execute("update games set status= 'USERWON' where sno={}".format(Ct))
                elif scores<score:
                    print("sorry computer won")
                    crsr.execute("update games set status= 'COMPUTERWON' where sno={}".format(Ct))

                else:
                    print("nice play draw")
                    crsr.execute("update games set status= 'DRAW' where sno={}".format(Ct))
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
                          print("user out")
                          print("Total Score=",scores)
                          break
                   else:
                        pass
               crsr.execute("update games set Cpoints={},Upoints={} where sno={}".format(score,scores,Ct)) 
               if scores>score:
                    print("congratulations you won")
                    crsr.execute("update games set status= 'USERWON' where sno={}".format(Ct))
               elif scores<score:
                    print("sorry computer won")
                    crsr.execute("update games set status= 'COMPUTERWON' where sno={}".format(Ct))
               else:
                    print("nice play draw")
                    crsr.execute("update games set status= 'DRAW' where sno={}".format(Ct))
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
                            print("user out")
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
                crsr.execute("update games set Cpoints={},Upoints={} where sno={}".format(scores,score,Ct))        
                if score>scores:
                    print("congratulations you won")
                    crsr.execute("update games set status= 'USERWON' where sno={}".format(Ct))   
                elif score<scores:
                    print("sorry computer won")
                    crsr.execute("update games set status= 'COMPUTERWON' where sno={}".format(Ct))
                else:
                    print("nice play, draw")
                    crsr.execute("update games set status= 'DRAW' where sno={}".format(Ct))
import mysql.connector
conn = mysql.connector.connect(host="localhost", user="root", password="")
crsr = conn.cursor()
crsr.execute("CREATE DATABASE IF NOT EXISTS sports_scoreboard")
crsr.execute("USE sports_scoreboard")
crsr.execute("""
    CREATE TABLE IF NOT EXISTS games (
        sno INT PRIMARY KEY,
        gamename VARCHAR(20),
        Cpoints INT,
        Upoints INT,
        status VARCHAR(20)
    )
""")
if gamename==1:
    crsr.execute("delete from games where status is null")    
    crsr.execute("select * from games")
    ft=len(crsr.fetchall())+1
    crsr.execute("insert into games (sno,gamename) values({},'{}')".format(ft,'FOOTBALL'))
    print ("""RULES U HAVE TO SELECT ODD OR EVEN THEN IF U WIN U HAVE TO SELECT DEFEND OR PLAY OTHERWISE COMPUTER WILL PROCEED 
U HAVE TO SELECT A NUMBER FROM 0-10 IF UR SELECTED NUMBER AND THE NUMBER BY COMPUTER IS SAME THEN U WILL GET A GOAL
AND IF UR SELECTED LESS THAN OR GREATER THE SELECTED NUMBER BY COMPUTER UR CHANCE WILL BE STOPPED""")
    football()
    crsr.execute("delete from games where status is null")   
else:
    crsr.execute("delete from games where status is null")    
    crsr.execute("select * from games")
    Ct=len(crsr.fetchall())+1
    crsr.execute("insert into games (sno , gamename)values({},'{}')".format(Ct,"CRICKET"))  
    print (""" RULES U HAVE TO SELECT ODD OR EVEN THEN IF U WIN U HAVE TO SELECT BATTING OR BOWLING  OTHERWISE COMPUTER WILL PROCEED 
U HAVE TO SELECT A NUMBER FROM 0-10 IF UR SELECTED NUMBER AND THE NUMBER BY COMPUTER IS SAME THEN UR CHANCE WILL BE STOPPED
AND IF UR SELECTED NUMBER IS NOT THE SAME AS COMPUTER UR SCORE WILL ADD UP IF UR IN  BATTING POSITION""")
    cricket()


conn.commit()
