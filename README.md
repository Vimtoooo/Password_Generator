# The Password Generator

This project allows you to casually generate a random and precise password with the combination of randomness within Python!

## Modules:

* **Python**:
    - `random`: Used to generate and manipulate over random decision making during process.
* **Java**:
    - `java.security.SecureRandom`: Package that provides cryptographically strong random numbers, making any generated passwords much harder to predict or crack.

### Process of the Program (Python):

1. First, we import random to obtain all methods from this module.
2. Initialize eight variables, where their corresponding pairs (`num1` and `num2` for example) will generate a random number in a specific range of integers.
3. Next, create eight more variables with their pairs by using multiple assignment to manipulate with the `chr()` function, helping us retrieve a random character from the ASCII Values.
4. Instantiate three other variables: A list containing all random chars, one which stores the length of the list (always eight) and a string for concatenating upcoming characters for building the final password.
5. Loop through the list of random chars by picking a random char, concatenating into the `final_password` string and removing the picked character from the list.
6. Finally, the loop terminates and prints out your new strong password!

#### Flowchart (Python Program):

![Flowchart of the program](images/flowchart_image.svg)

## The Java Implementation:

For an extra challenge, I had a go on making another password generator, but in Java!

### Process of the Program (Java):

1. Import the `java.security.SecureRandom` package to deliver high-security passwords for the users, `java.util.InputMismatchException` for handling non int entries by the user and the `java.util.Scanner` for user input.
2. Scanner is initialized and User is prompted to insert the length for the password to be generated, noting that if the passed argument is not a number, the `InputMismatchException` will be thrown, closing the scanner.
3. If user passed zero into the `lenOfPassword` variable, method overloading will occur to set the length of the password to eight (by default), else, pass the inserted integer.
4. GUARD CLAUSE: If the number is negative, throw an `IndexOutOfBoundsException` and close the scanner.
5. Instantiate three variables: `allString` which stores all possible characters, `finalPassword` StringBuilder for concatenating each random char and the `random` SecureRandom type variable for secure random operations.
6. Create another variable `randomInt` storing the randomly picked integer.
7. Concatenate the randomly picked char by using the `charAt(randomInt)` method with the inserted integer.
8. Decrement the `lenOfPassword` variable.
9. Repeat steps 6, 7 and 8 until `lenOfPassword` reaches zero.
10. Return the password, type-casting it into a String type.
11. Close the scanner.

#### How to run the Java File:

UV makes a conflict with the `passwordGenerator.java` file, thinking that it's a Python file when it is not (not the same syntax), but this would happen if you try debugging it. So to successfully run the program, type in the terminal:

```
java passwordGenerator.java
```

This will run the java program with ease.