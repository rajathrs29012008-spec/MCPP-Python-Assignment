# MCPP-Python-Assignment
NAME :- RAJATH RS ,
USN :- MT26CI074 ,
SECTION :- F .

## Introduction

This repository contains four Python programs developed as part of my MCPP (Mathematical and Computational Programming with Python) assignment. The main objective of these programs is to understand basic Python programming concepts and learn how to apply them to solve different problems.

Through these programs, I have practised functions, loops, conditional statements, user input, mathematical operations, pattern printing, and modules.

## 1. Calculator Program (`calculator.py`)

### Description

The calculator program performs basic mathematical operations based on the user's choice. It accepts numbers from the user and calculates the result using arithmetic operators.

### Working


1. It displays the available mathematical operations.
2. The program asks the user to enter two numbers.
3. The user selects an operation.
4. Based on the selected operation, the program performs the calculation.
5. Finally, it displays the result.

### Concepts Used

- `input()` – To accept values from the user.
- `float()` – To convert input into numerical values.
- Conditional statements (`if`, `elif`, `else`) – To select the operation.
- Arithmetic operators (`+`, `-`, `*`, `/`) – To perform calculations.
- Functions – To organise the program logic.

### Learning Outcome

This program helped me understand how to perform mathematical calculations using Python and how conditional statements can be used to make decisions based on user input.

## 2. patterns.py – Prime Number Program

### Description
This program prints all prime numbers between 2 and 100 using nested `for` loops. It checks whether each number is divisible by any number other than 1 and itself. If a divisor is found, the `break` statement stops the inner loop. If no divisor is found, the `else` block prints the number as a prime number.

### Concepts Used
- Nested `for` loops
- `range()` function
- Modulus operator (`%`)
- `break` statement
- `for-else` statement
- `print()` with the `end` parameter

### Sample Output
```text
2 , 3 , 5 , 7 , 11 , 13 , 17 , 19 , 23 , 29 ,
31 , 37 , 41 , 43 , 47 , 53 , 59 , 61 , 67 ,
71 , 73 , 79 , 83 , 89 , 97 ,

## 3. Main Program (`main.py`)

### Description

The main program demonstrates the concept of Python modules and code reusability. It imports the `mymath.py` module and uses the functions defined inside it.

### Working

1. The program imports the `mymath` module using the `import` statement.
2. It displays the available mathematical functions.
3. The user selects a function to execute.
4. Based on the selection, the corresponding function from `mymath.py` is called.
5. The result is displayed to the user.

### Concepts Used

- `import` statement – To include an external Python module.
- Modules – To organise reusable code.
- Functions – To perform specific operations.
- Conditional statements – To process the user's choice.
- User input – To interact with the program.

### Learning Outcome

This program helped me understand how Python modules work and how functions written in one file can be reused in another file without rewriting the same code.

## 4. Mathematical Module (`mymath.py`)

### Description

The `mymath.py` file is a user-defined Python module containing mathematical functions. These functions can be imported and used in other Python programs.

### Functions

**1. Factorial**

The factorial function calculates the factorial of a given non-negative integer. It uses multiplication and repetition to calculate the result.

For example, the factorial of 5 is 120.

**2. Prime Number**

The prime number function checks whether a given number is prime or not. A prime number is a number greater than 1 that has exactly two factors: 1 and itself.

**3. Reverse Number**

The reverse number function reverses the digits of a given integer.

For example, if the input is 1234, the reversed number is 4321.

**4. Even Number**

The even number function detects wether the given number is even or not.

for example, if the input is 4, then program gives its prime number

### Concepts Used

- Function definition using `def`.
- Loops.
- Conditional statements.
- Arithmetic operators.
- Return statements.
- User-defined modules.

### Learning Outcome

This program helped me understand how to create my own Python module and define reusable functions for different mathematical operations.

## Technologies Used

- Python 3
- Visual Studio Code
- Git and GitHub

## How to Run the Programs

1. Clone or download this repository.
2. Open the project folder in Visual Studio Code.
3. Make sure Python 3 is installed.
4. Open the terminal in the project folder.
5. Run the required program using:

```bash
python calculator.py
```

For the pattern program:

```bash
python patterns.py
```

For the module-based program:

```bash
python main.py
```

**Note:** The `mymath.py` file is imported by `main.py`, so both files should be kept in the same folder.

## Overall Learning Outcome

By completing this assignment, I gained practical experience in Python programming. I learned how to accept user input, perform mathematical operations, use loops to generate patterns, define functions, and create user-defined modules.

This assignment also improved my understanding of logical thinking, problem-solving, and code reusability. It provided a foundation for learning more advanced programming concepts in the future.

---

**Author:** Rajath R S

**Repository:** MCPP Python Assignment
