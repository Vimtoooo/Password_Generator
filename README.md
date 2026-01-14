# The Password Generator

This project allows you to casually generate a random and precise password with the combination of randomness within Python!

## Modules:

* `random`: Used to generate and manipulate over random decision making during process.

### Process of the Program:

1. First, we import random to obtain all methods from this module.
2. Initialize eight variables, where their corresponding pairs (`num1` and `num2` for example) will generate a random number in a specific range of integers.
3. Next, create eight more variables with their pairs by using multiple assignment to manipulate with the `chr()` function, helping us retrieve a random character from the ASCII Values.
4. Instantiate three other variables: A list containing all random chars, one which stores the length of the list (always eight) and a string for concatenating upcoming characters for building the final password.
5. Loop through the list of random chars by picking a random char, concatenating into the `final_password` string and removing the picked character from the list.
6. Finally, the loop terminates and prints out your new strong password!

#### Flowchart:

![Flowchart of the program](images/flowchart_image.svg)