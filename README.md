# Library Management System (Python OOP + CLI)

## Project Overview

This project is a simple Library Management System built using Python
and Object-Oriented Programming (OOP).\
It allows managing books, members, and borrowing activities through a
command-line interface (CLI).

## Features

-   Add and remove books
-   Register library members
-   Borrow and return books
-   View all books and members
-   Prevent borrowing unavailable books
-   Automatically track borrowed books per member
-   Simple and interactive CLI menu

## Project Structure

The system consists of the following classes:

### 1. Book

Represents a book with: - title\
- author\
- ISBN\
- status (available/borrowed)

### 2. Member

Represents a library member with: - name\
- member ID\
- list of borrowed books

### 3. Library

Handles operations such as: - adding/removing books - registering
members - listing books and members - issuing and returning books

### 4. CLI System

A text-based menu that allows users to interact with the library system.

## How to Run

1.  Ensure you have Python installed (\>= 3.8)
2.  Save the project files in a folder
3.  Run the program using:

    python main.py

The CLI menu will appear, and you can choose actions by entering the
corresponding number.

## Future Improvements

-   Save and load data using JSON or a database\
-   Search books by title, author, or ISBN\
-   Add borrow limits per member\
-   Add GUI using Tkinter or PyQt\
-   Prevent duplicate book entries\
-   Track borrowing history

## Requirements

No external libraries are required for running the core system.

## Author

This project was created as part of a Python OOP learning exercise.
