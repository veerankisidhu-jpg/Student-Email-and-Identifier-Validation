# Student-Email-and-Identifier-Validation
Name:V.Siva Sambhavi 
 Roll number:N26V01A0389
 section:05
Student Email and Identifier Validation
1. Project Description
This project validates student email-like strings and registration identifiers using Python.

It checks whether the entered values follow the formatting rules and reports missing components, malformed separators, and invalid character groups.
2. Objectives
- Validate student email addresses.
- Detect missing or extra @ symbols.
- Check username and domain components.
- Identify invalid characters and malformed separators.
- Validate student registration identifiers.
- Display clear error messages.
3. Technologies Used
- Python 3
- Strings
- String operations
- Lists
- Functions
- Conditional statements
- Loops
- User input and output
4. Validation Rules
Email rules
- Email must not be empty.
- Exactly one @ symbol must be present.
- Username and domain must not be missing.
- Username may contain letters, digits, dots, underscores, and hyphens.
- Username cannot start or end with a dot.
- Consecutive dots are not allowed in the username or domain.
- Domain must contain a dot and a valid extension.
- Domain sections cannot start or end with a hyphen.
Registration ID rules
Example: 23CS001
- Exactly 7 characters.
- First 2 characters must be digits.
- Characters 3 and 4 must be uppercase letters.
- Last 3 characters must be digits.
- Only uppercase letters and digits are allowed.
You can modify these rules according to your institution's registration ID format.
5. Files
Student-Validation/
│
├── student_validation.py
└── README.md
6. How to Run
1. Install Python 3.
2. Save the program as student_validation.py.
3. Open a terminal or command prompt in the project folder.
4. Run:
python student_validation.py
7. Sample Input
Enter student email: student01@example.com
Enter registration ID: 23CS001
8. Sample Output
STUDENT EMAIL AND IDENTIFIER VALIDATION
--------------------------------------
Enter student email: student01@example.com
Enter registration ID: 23CS001

Email: student01@example.com
Status: Valid

Registration ID: 23CS001
Status: Valid
9. Invalid Input Example
Enter student email: student..01@examp..le
Enter registration ID: 2aCS0X1
The program reports errors such as:
- Email domain extension is missing.
- Email contains consecutive dots.
- First 2 registration ID characters must be digits.
- Last 3 registration ID characters must be digits.
10. Conclusion
This project demonstrates how Python string operations, loops, conditions, and functions can be used to validate student information and detect formatting errors.
