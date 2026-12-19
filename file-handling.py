
try:
    name=input("Enter student name: ")
    marks=int(input("Enter marks: "))

    f=open("student.txt","w")
    f.write(name+"\n")
    f.write(str(marks))
    f.close()

    f=open("student.txt","r")
    data=f.read()
    f.close()

    if data=="":
        print("File is empty")
    else:
        print("Student details:")
        print(data)

except ValueError:
    print("Invalid marks! Enter a number.")

except FileNotFoundError:
    print("File not found!")
