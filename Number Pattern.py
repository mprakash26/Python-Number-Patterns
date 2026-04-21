'''#1
n=int(input())
val=1
for row in range(1,n+1):
    for col in range(1,n+1):
        print(val,end='')
    print()
    val+=1
    
#2
n=int(input())
for row in range(1,n+1):
    val=1
    for col in range(1,n+1):
        print(val,end='')
        val+=1
    print()
    

#3
n=int(input())
val=1
for row in range(1,n+1):
    for col in range(1,n+1):
        print(val,end='')
    print()
    val+=1
    

#4
n=int(input())
val=n
for row in range(1,n+1):
    for col in range(1,n+1):
        print(val,end='')
    print()
    val-=1

#5
n=int(input())
val=n
for row in range(1,n+1):
    for col in range(1,n+1):
        print(val,end='')
    print()
    val-=1

#6
n=int(input())
for row in range(1,n+1):
    val=n
    for col in range(1,n+1):
        print(val,end='')
        val-=1
    print()

#7
n=int(input())
val=n
for row in range(1,n+1):
    for col in range(1,n+1):
        if row>=col:
            print(val,end='')
        else:
            print(' ',end='')
    print()
    val-=1 

#8
n=int(input())
for row in range(1,n+1):
    val=row
    for col in range(1,n+1):
        print(val,end=' ')
        if row%2==1:
            val+=1
        else:
            val+=2
    print()


#9
n=int(input())
for row in range(1,n+1):
    val=row
    for col in range(1,n+1):
        print(val,end=' ')
        if row%2==1:
            val+=1
        else:
            val+=row
    print()
'''

#10
n=int(input())
spaces=n-1
stars=1
for row in range(1,n+1):
    val=1
    for sp in range(1,spaces+1):
        print(' ',end=' ')
    for st in range(1,stars+1):
        print(val,end=' ')
        if st<=stars//2:
            val+=1
        else:
            val-=1
    print()
    stars+=2
    spaces-=1 


        







































    
'''
n=int(input())
spaces=0
value=n
for row in range(1,n+1):
    for sp in range(1,spaces+1):
        print(' ',end='')
    for val in range(value,0,-1):
        print(val,end='')
    print()
    spaces+=1
    value-=1 '''









