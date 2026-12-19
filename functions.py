import math
def largest():
    a=(int)(input('Enter number 1'))
    b=(int)(input('Enter number 2'))
    c=(int)(input('Enter number 3'))
    largest=a if a>b and a>c else b if b>c and b>a else c 
    print('Largest of three numbers is ',largest)

def checkprime():
    a=int(input('Enter number to check for prime'))
    flag=0
    
    for i in range(2,int(math.sqrt(a)) + 1):  
        if a%i == 0:
            flag=1

    if flag != 1:
        print('PRIME')
    else:
        print('NOT PRIME')

def avg():
    print('Input a list of marks one by one')
    a=[]
    for i in range(5):
        a[i]=int(input('Enter marks of subject ',i+1))

    average=float((a[0]+a[1]+a[2]+a[3]+a[4])/5.0)
    return average

def add(x,y):
    print(x+y)

def subtract(x,y):
    print(x-y)

def multiply(x,y):
    print(x*y)

def divide(x,y):
    print(x/y)


def calculator():
    print('enter 1 for addition')
    print('enter 2 for subtraction')
    print('enter 3 for multiplication')
    print('enter 4 for division')
    ch=int(input('Enter choice:'))
    print('enter two numbers one by one')
    x=int(input('Enter first number'))
    y=int(input('Enter second number'))
    match ch:
        case 1:
            add(x,y)
        case 2:
            subtract(x,y)
        case 3:
            multiply(x,y)
        case 4:
            divide(x,y)
        case _:
            print('invalid choice')


