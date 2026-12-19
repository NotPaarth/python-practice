
name=input("Enter name: ")
marks=input("Enter marks: ")

f=open("student.txt", "w")
f.write(name+"\n")
f.write(marks+"\n")
f.close()

print("Data saved successfully")

f=open("student.txt", "r")

print("Student details:")
print("Name:", f.readline().strip())
print("Marks:", f.readline().strip())

f.close()
