
def add_student():
    name=input("Enter student name: ")
    roll=input("Enter roll number: ")

    try:
        marks=float(input("Enter marks: "))
    except ValueError:
        print("Invalid marks!")
        return

    f=open("students.txt","a")
    f.write(name+","+roll+","+str(marks)+"\n")
    f.close()

    print("Student added successfully!")


def view_students():
    try:
        f=open("students.txt","r")
        data=f.readlines()
        f.close()

        if len(data)==0:
            print("No student records found.")
        else:
            for i in data:
                name,roll,marks=i.strip().split(",")
                print("Name:",name,"Roll No:",roll,"Marks:",marks)

    except FileNotFoundError:
        print("No records found.")


def search_student():
    roll=input("Enter roll number to search: ")

    try:
        f=open("students.txt","r")
        found=False

        for i in f:
            name,r,marks=i.strip().split(",")

            if r==roll:
                print("Name:",name)
                print("Roll No:",r)
                print("Marks:",marks)
                found=True
                break

        f.close()

        if found==False:
            print("Student not found.")

    except FileNotFoundError:
        print("No records found.")


def average_marks():
    try:
        f=open("students.txt","r")
        total=0
        count=0

        for i in f:
            name,roll,marks=i.strip().split(",")
            total=total+float(marks)
            count=count+1

        f.close()

        if count==0:
            print("No student records found.")
        else:
            avg=total/count
            print("Average marks:",avg)

    except FileNotFoundError:
        print("No records found.")


while True:
    print("\n1. Add student")
    print("2. View all students")
    print("3. Search student by roll number")
    print("4. Calculate average marks")
    print("5. Exit")

    try:
        ch=int(input("Enter your choice: "))

        if ch==1:
            add_student()

        elif ch==2:
            view_students()

        elif ch==3:
            search_student()

        elif ch==4:
            average_marks()

        elif ch==5:
            print("Exiting program...")
            break

        else:
            print("Invalid choice!")

    except ValueError:
        print("Please enter a valid number!")
