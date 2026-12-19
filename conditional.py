n=int(input("Enter a number to check for odd or even"))
if n%2 == 0:
    print('entered number is even')
else:
    print('Entered number is odd')


marks=float(input("Enter marks of subject 1"))

grade='default'

if marks>80.0:
    grade='A'
elif marks>60:
    grade='B'
elif marks>40:
    grade = 'C'
else:
    grade = 'F'

print('Your grade is ',grade)

year=int(input("Enter a year"))

is_year=(year%400 == 0) or (year % 4 == 0 and year % 100 != 0)

if is_year:
    print('Leap Year')
else:
    print('Not a Leap Year')


def calculator():
    print('enter 1 for addition')
    print('enter 2 for subtraction')
    print('enter 3 for multiplication')
    print('enter 4 for division')
    ch=input('Enter choice:')
    print('enter two numbers one by one')
    x=input('Enter first number')
    y=input('Enter second number')
    match ch:
        case 1:
            print(x+y)
        case 2:
            print(x-y)
        case 3:
            print(x*y)
        case 4:
            print(x/y)
        case _:
            print('invalid choice')