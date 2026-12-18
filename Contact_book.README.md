# Contact Book using Python

## Project Description
The Contact Book is a simple menu-driven application developed using Python. It allows users to manage contact information such as names, phone numbers, and email addresses.

The application stores contact details in a JSON file so that the data remains saved even after the program is closed or restarted.

## Features
- Add new contacts
- List all saved contacts
- Search contacts using partial names
- Edit existing contact details
- Delete contacts
- Store contact data in a JSON file
- Automatically load saved contacts when the program starts
- Start with an empty contact book if the file is missing or corrupted
- Menu-driven user interface

## Technologies Used
- Python
- JSON
- File Handling
- Exception Handling

## Project Structure
ContactBook/
- contact_book.py
- contacts.json
- README.md

## How to Run the Program
1. Install Python on your computer.
2. Create a project folder named ContactBook.
3. Save the Python code as contact_book.py.
4. Open the terminal or command prompt in the project folder.
5. Run the following command:

   python contact_book.py

6. The Contact Book menu will appear.
7. Select an option to add, list, search, edit, or delete contacts.

## Data Storage
The application uses a JSON file named contacts.json to store contact information.

Whenever a contact is added, edited, or deleted, the updated data is saved to the JSON file.

When the application starts, it loads the saved contacts automatically.

If the JSON file is missing or corrupted, the application starts with an empty contact list.

## Expected Outcome
A fully functional Contact Book application that allows users to manage contact details efficiently and preserves data between program runs.

## Conclusion
This project demonstrates the use of Python functions, lists, dictionaries, file handling, JSON data storage, exception handling, and menu-driven programming to create a simple contact management system.
