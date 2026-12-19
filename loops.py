def print1to100():
    for i in range(1,101):
        print(i)

def printtable():
    step=int(input("Enter the number whose table you want to print"))
    for i in range(1,11):
        print(step,'x',i,':',step*i)


def countvowels():
    word=input('Enter word')
    vc=0
    for i in range(len(word)):
        if word[i] in 'aeiouAEIOU':
            vc+=1
    print('Number of vowels is ',vc)

def countprimes():
    num=int(input("Enter number to check for prime"))
    flag=0
    for i in range(2,num**0.5):
        if num%i==0:
            flag=1

    if(flag):
        print("Not Prime")
    else:
        print('Prime')