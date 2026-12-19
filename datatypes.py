Aint=5;
Bfloat=6.9
Cstring='mera nam hai paarth'
Dbool=True

cels=input("Enter temperature in celsius\n")
fahr=(float)(cels)*9.0/5+32
print('Temperature in Fahrenheit is ',fahr,' degrees')


len=float(input('Enter rectangle\'s length'))
bre=float(input("Enter rectangle's breadth"))

area=len*bre;
peri=2*(len+bre)
print('Area is ',area)
print('perimeter is ',peri)

if 4 > 5 or 2 < 4:
    print('the earth is round')
else:
    print('the earth is flat')