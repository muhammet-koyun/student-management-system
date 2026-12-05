Student Management System

A simple command-line Student Management System built with Python and Object-Oriented Programming (OOP).

This project allows users to manage student records through an interactive menu. It was developed to practice Python fundamentals, OOP principles, modular programming, lists, functions, loops, and error handling.

Features

Add Students: Create student records with a name, unique 7-digit student ID, department, and grades.

Show Students: Display all registered students.

Find Students: Search for a student using their student ID.

Update Students: Modify a student's name, department, or grades.

Remove Students: Delete a student record using their student ID.

Input Validation: Check student IDs and grade inputs.

Error Handling: Handle invalid numeric input using try and except.

Project Structure

student-management-system/
│
├── main.py
├── student.py
├── utils.py
└── README.md

main.py: Runs the application and manages the interactive menu.

student.py: Defines the Student class and its attributes and methods.

utils.py: Contains helper functions for adding, finding, updating, removing, and checking student records.

Requirements

Python 3.x

No external libraries required.

How to Run

Clone the repository:

git clone YOUR_REPOSITORY_URL

Navigate to the project directory:

cd student-management-system

Run the application:

python main.py

Student ID and Grade Rules

Student IDs must contain exactly 7 digits.

Student IDs must be unique.

Grades must be between 0 and 100.

The number of grades must be zero or a positive integer.

Technical Concepts Practiced

Python classes and objects

Constructors and self

Object attributes and methods

__str__ magic method

Lists and list operations

Functions and parameters

Return values

Loops and conditional statements

Input validation

Exception handling (try / except)

Modules and imports

Basic separation of responsibilities across files

Note

Student records are stored in memory while the application is running. They are not saved to a database or file, so records are cleared when the program exits.

Author

Developed as part of my Python and Object-Oriented Programming learning journey.
