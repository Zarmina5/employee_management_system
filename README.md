# Employee Management System

## Overview

This is a simple Employee Management System built with Python. It is a console-based application that stores employee records in a JSON file. The project allows users to add, display, search, update, and delete employee records.

The main goal of this project was to practice Python fundamentals, file handling, JSON, modular programming, and basic object-oriented programming (OOP).

---

## Features

* Add a new employee
* Display all employees
* Search an employee by ID
* Update employee information
* Increase salary by a specific amount
* Decrease salary by a specific amount
* Change department
* Delete an employee
* Store employee records in a JSON file
* Prevent duplicate employee IDs

---

## Project Structure

```
Employee-Management-System/
│
├── main.py
├── operations.py
├── employees.py
├── file_handler.py
└── employees.json
```

### main.py

Displays the menu and calls the required functions.

### operations.py

Contains all the CRUD operations:

* Add employee
* Display employees
* Search employee
* Update employee
* Delete employee

### employees.py

Contains the `Employee` class with:

* Constructor
* increase_salary()
* decrease_salary()
* change_department()

### file_handler.py

Handles reading and writing data to the JSON file.

### employees.json

Stores all employee records.

---

## Concepts Used
=> Functions
=> Loops
=> Conditional statements
=> Lists
=> Dictionaries
=> Modules
=>Classes and Objects
=> Constructors
=> Methods
=> File Handling
=>JSON
=> CRUD Operations

---

## What I Learned

While building this project, I learned many concepts that were confusing at first.

## Understanding the Data Structure

When the program reads data from the JSON file, it gets a list of employees.

Each employee inside that list is stored as a dictionary.

### Why a loop is needed

To search, update, or delete an employee, the program must check every employee one by one until it finds the correct ID.



### Why JSON uses dictionaries

JSON cannot store Python objects.

It can only store simple data types like:

=> strings
=> numbers
=> lists
=> dictionaries
=> booleans

Because of this, employee objects must be converted into dictionaries before saving.

---

### Difference between a dictionary and an object

A dictionary stores only data.

An object stores both data and methods.

For example, only the Employee object can use methods like:

=> increase_salary()
=> decrease_salary()
=> change_department()

A dictionary cannot call these methods.

---

### Constructor vs Methods

The constructor creates an Employee object.

Methods perform actions on an existing Employee object.

For example:

=> Constructor creates the employee.
=> increase_salary() increases salary.
=> decrease_salary() decreases salary.
=> change_department() changes the department.

---

### Creating an object from existing data

When updating an employee, the program does not create a new employee.

It creates an Employee object using the information of the employee that already exists in the JSON file.

This object is then used to call the class methods.

---

### Updating the dictionary after using class methods

Class methods only change the Employee object.

The dictionary is not updated automatically.

After calling a class method, the updated value must be copied back into the dictionary before saving it to the JSON file.

---

### Saving changes

Any changes made to employee records exist only in memory until they are written back to the JSON file.

After adding, updating, or deleting records, the program saves the updated data to keep the changes.

---

## Challenges I Faced

During this project, I struggled with:

=> Understanding the difference between objects and dictionaries.
=> Knowing when to create an object.
=> Understanding the purpose of constructors.
=> Understanding why JSON cannot store Python objects.
=> Remembering to save changes after updating data.
=> Understanding that class methods update objects, not dictionaries.

Working through these challenges helped me understand how objects and JSON work together.

---

## Future Improvements

Some improvements that can be added later:

=> Input validation
=> Better error handling
=> Search by employee name
=> Sort employees
=> Calculate yearly salary
=> Login system
=> Store Employee objects directly in memory and convert them to dictionaries only when saving

---

## Author

Developed by Zarmina Rehman as a Python practice project to strengthen programming fundamentals, JSON file handling, and object-oriented programming concepts.
