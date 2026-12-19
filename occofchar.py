inputstring=input("Enter a sample string")
size=256
ch=[0]*size  
for i in range(len(inputstring)):
    ch[ord(inputstring[i])]+=1
for i in range(size):
    if ch[i] != 0 and i!=32:
        print(chr(i),': ',ch[i])
