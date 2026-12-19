=====================================================
 PYTHON BEGINNER CHALLENGE - TASK 2
 Student Management System
=====================================================

Name    : Paarth Dev Srivastava
Branch  : AI and Data Science (B.Tech, 1st Year)
College : LNMIIT, Jaipur


-----------------------------------------------------
1. ABOUT THIS REPOSITORY
-----------------------------------------------------
This repository has my work for the Python Beginner Challenge (Task 2).
It has two parts:

Part 1 - Python fundamentals (small practice programs)
Part 2 - Mini-project: a command-line Student Management System

The mini-project is in the file:  miniproject.py


-----------------------------------------------------
2. ABOUT THE PROJECT
-----------------------------------------------------
The Student Management System is a menu-driven program that runs in the
terminal. It lets the user store and look up student records. All records
are saved in a text file (students.txt), so the data is still there after
the program is closed and opened again.

Features:
  1. Add student                    - enter name, roll number and marks
  2. View all students              - shows every saved record
  3. Search student by roll number  - finds one student
  4. Calculate average marks        - average marks of all students
  5. Exit                           - closes the program

Other things the program handles:
  - If marks are not a number, it shows "Invalid marks!" and does not crash.
  - If the menu choice is not a number, it asks again.
  - If students.txt does not exist yet, it shows "No records found."
  - If students.txt is empty, it shows "No student records found."


-----------------------------------------------------
3. HOW TO RUN
-----------------------------------------------------
Requirements: Python 3 installed on your computer.
To check, open a terminal and type:

    python --version

Steps:
  1. Download or clone this repository.
  2. Open a terminal in the folder that has miniproject.py.
  3. Run:

         python miniproject.py

     (On some systems use "python3 miniproject.py")

  4. Type a number from 1 to 5 and press Enter to use the menu.

Note: students.txt is created automatically when you add the first
student. You do not need to create it yourself.


-----------------------------------------------------
4. SAMPLE RUN
-----------------------------------------------------
1. Add student
2. View all students
3. Search student by roll number
4. Calculate average marks
5. Exit
Enter your choice: 1
Enter student name: Rahul
Enter roll number: 101
Enter marks: 85
Student added successfully!

Enter your choice: 2
Name: Rahul Roll No: 101 Marks: 85.0


-----------------------------------------------------
5. HOW DATA IS STORED
-----------------------------------------------------
Each student is saved as one line in students.txt in this format:

    name,roll,marks

Example:

    Rahul,101,85.0
    Aman,102,72.5

Because a comma separates the values, please do not use a comma
inside a student's name.


-----------------------------------------------------
6. PYTHON CONCEPTS USED IN THE PROJECT
-----------------------------------------------------
- Functions:
  The code is split into add_student(), view_students(),
  search_student() and average_marks(). Each function does one job,
  which keeps the code clean and easy to read.

- Input and output:
  input() takes values from the user and print() shows results.

- Type conversion:
  input() always gives a string, so int() and float() are used to
  convert it into numbers.

- Loops:
  A "while True" loop keeps showing the menu until the user chooses
  Exit (option 5), which stops the loop using "break".
  "for" loops are used to go through the lines of the file.

- Conditional statements:
  if / elif / else decides which function to run for the user's choice.

- File handling:
  open() with mode "a" (append) adds a new student without deleting old
  ones. Mode "r" (read) is used to read the saved records. Data stays
  saved after the program closes.

- Error handling (try-except):
  ValueError handles wrong number input.
  FileNotFoundError handles the case when the data file is missing.

- String methods:
  strip() removes the extra newline at the end of each line.
  split(",") breaks a saved line back into name, roll and marks.


-----------------------------------------------------
7. SCREENSHOTS
-----------------------------------------------------
Screenshots of the program working are in the "screenshots" folder:

  - screenshots/add_student.png     (adding a student)
  - screenshots/view_students.png   (viewing all students)
  - screenshots/search_student.png  (searching by roll number)


-----------------------------------------------------
8. PART 1 FILES (PRACTICE PROGRAMS)
-----------------------------------------------------
  hello.py          - introduction and print statements
  datatypes.py      - data types, temperature conversion, rectangle
  conditional.py    - even/odd, grade, leap year, calculator
  loops.py          - loop exercises
  strings.py        - strings, lists and dictionaries
  functions.py      - functions (largest of three, prime check)
  file-handling.py  - writing to a file and reading it back
  try-except.py     - handling invalid input
  studentsname.py   - saving a student's name and marks to a file
  occofchar.py      - counting how many times each character appears


-----------------------------------------------------
9. WHAT I LEARNED
-----------------------------------------------------
This was my first time writing a README and a full Python project.
I learned how to break a big problem into small functions, how to save
data in files, and how to stop a program from crashing on wrong input.


-----------------------------------------------------
10. POSSIBLE IMPROVEMENTS
-----------------------------------------------------
  - Stop duplicate roll numbers from being added.
  - Check that marks are between 0 and 100.
  - Allow editing and deleting a student record.
  - Use the "with open(...)" style so files always close safely.
