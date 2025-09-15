    # ID CARD GENERATOR
    #### Video Demo:  https://youtu.be/VGRbS8Ou8lo
    #### Description:
    1. Main() function
This is the main function that organizes the execution of the program.
It displays a welcome message and enters the questions sequentially: name, age, country, e-mail and gender.
After receiving the answers, it prints a thank you and farewell message.
2. Function C() - Name
Asks the user to enter his or her name.
It uses the strip() method to remove extra spaces around the name and capitalize() to make the first letter uppercase and the rest lowercase.
It has a filter that avoids names containing bad words or insults, displaying a message if the name contains one of these terms.
If the name is valid, a welcome message is displayed with the user's name in a visual table.
3. S() Function - Age
Requests the user's age.
Depending on the age, the program offers specific comments based on age ranges (for example, if you are between 1 and 17 years old, the message will be “You are so young”, if you are between 31 and 50 years old, it asks if you have a family, etc.).
If the user enters an invalid age (e.g., negative or outside the expected range), the code handles it and does not allow the user to continue without a proper response.
4. Function H() - Country
Requests the user's country of residence.
If the country entered is “Spain”, the program prints a special message (“Olé 💃”).
If the country is not recognized (or is misspelled), it displays an error message saying “That's not a country!”.
5. O() Function - Email
Asks for the user's email address.
Uses the validators library to check if the email format is valid.
If the email is valid, it is displayed in a visual table. If it is not valid, it displays a message indicating that the email is not correct.
6. Python() function - Gender
Prompts the user for their gender.
If the gender entered is “Male” or “Female”, a message and a basic graphic (symbolizing the gender with a simple visual layout) is displayed.
If the gender is neither “Male” nor “Female”, a message is printed saying that the gender was not found.
7. Error Handling
In several functions, the code catches errors using try-except blocks, which ensures that the program does not halt if the user enters something unexpected (e.g., a non-numeric value when a number is expected).
Flow Summary:
The program displays an introductory message.
It then prompts for answers to the following questions in order: name, age, country, email, and gender.
For each answer, the entries are validated and interactive messages are displayed based on what the user enters.
After collecting all the information, the program says goodbye to the user.
Remarks:
The code is quite structured, although some fragments such as the bad word conditions could be optimized to be more scalable (e.g., using lists instead of multiple or).
The function for email validation is well implemented, taking advantage of the validators library to simplify validation.

