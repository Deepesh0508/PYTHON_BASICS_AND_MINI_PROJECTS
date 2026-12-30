d1={"0":"zero","00":"","000":"","01":"one","02":"two","03":"three","04":"Four","05":"five",
    "06":"six","07":"seven","08":"eight","09":"nine","10":"ten",
    "20":"twenty","30":"thirty","40":"forty","50":"fifty","60":"sixty",
    "70":"seventy","80":"eighty","90":"ninety","11":"eleven","12":"twelve",
    "13":"thirteen","14":"fourteen","15":"fifteen","16":"sixteen",
    "17":"seventeen","18":"eighteen","19":"nineteen"}

dc2={"1":"hundred","2":"thousand","3":"lakh","4":"crore"}


def two(x):
    if x in d1:
        print(d1[x],end=" ")
    else:
       y,z=tuple(x)
       print(d1[y+'0'],d1["0"+z],end=" ")
while True:
    no=input("ENTER A NUMBER...")
    size=len(no)
    if size==1:
        if no!="0":
            print(d1["0"+no[0]])
        else:
            print("zero")
    elif size == 2:
       two(no)
       print()
    elif size ==3:
        a,b=no[0],no[1:4:1]
        print((d1["0"+a]),dc2["1"],end=" ")
        two(b);print()
    elif size ==4:
        a,b,c=no[0],no[1],no[2:4:1]
        print(d1["0"+a],dc2["2"],end=" ")
        if b!="0":
            print(d1["0"+b],dc2["1"],end=" ")
        two(c);print()
    elif size ==5:
        a,b,c=no[0:2:1],no[2],no[3:5:1]
        two(a);print(dc2["2"],end=" ")
        if b!="0":
           print(d1["0"+b],dc2["1"],end=" ")
        two(c);print()
    elif size ==6:
        a,b,c,d=no[0],no[1:3:1],no[3],no[4:7:1]
        print(d1["0"+a],dc2["3"],end=" ")
        two(b)
        if b!="00":
            print(dc2["2"],end=" ")
        if c!="0":
            print(d1["0"+c],dc2["1"],end=" ")
        two(d);print()
    elif size ==7:
        a,b,c,d=no[0:2:1],no[2:4:1],no[4],no[5:7:1]
        two(a)
        print(dc2["3"],end=" ")
        two(b)
        if b!="00":
            print(dc2["2"],end=" ")
        if c!="0":
            print(d1["0"+c],dc2["1"],end=" ")
        two(d);print()
    elif size ==8:
        a,b,c,d,e=no[0],no[1:3:1],no[3:5:1],no[5],no[6:8:1]
        print(d1["0"+a],dc2["4"],end=" ")
        two(b)
        if b!="00":
            print(dc2["3"],end=" ")
        two(c)
        if c!="00":
            print(dc2["2"],end=" ")
        if d!="0":
            print(d1["0"+d],dc2["1"],end=" ")
        two(e);print()
    elif size ==9:
        a,b,c,d,e=no[0:2:1],no[2:4:1],no[4:6:1],no[6],no[7:9:1]
        two(a);print(dc2["4"],end=" ")
        two(b)
        if c!="00":
           print(dc2["3"],end=" ")
        two(c)
        if c!="00":
           print(dc2["2"],end=" ")
        if d!="0":
            print(d1["0"+d],dc2["1"],end=" ")
        two(e);print()


