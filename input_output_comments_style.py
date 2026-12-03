"""
INPUT, OUTPUT, COMMENTS AND STYLE IN PYTHON
===========================================

Run this file with:  py input_output_comments_style.py

-------------------------------------------------------------------
1. OUTPUT  -  print()
-------------------------------------------------------------------
print() sends text (or values) to the screen (the "standard output").
 - You can print several items; by default they are separated by a space.
 - sep="..."  changes the separator between items.
 - end="..."  changes what is printed at the end (default is a newline).
 - f-strings (f"...{variable}...") let you embed values inside text.

-------------------------------------------------------------------
2. INPUT  -  input()
-------------------------------------------------------------------
input("prompt") pauses the program, shows the prompt, and waits for the
user to type something and press Enter.
 - It ALWAYS returns a string (str), even if the user types digits.
 - To do maths, convert it: int("5"), float("2.5").

-------------------------------------------------------------------
3. COMMENTS
-------------------------------------------------------------------
Comments are notes for humans; Python ignores them.
 - Single-line comment: starts with #
 - Inline comment: a # after code on the same line
 - Multi-line notes: use several # lines, or a triple-quoted string.
   A triple-quoted string placed first in a file/function is a
   "docstring" - official documentation that tools can read (help()).
 Good comments explain WHY something is done, not just WHAT.

-------------------------------------------------------------------
4. STYLE (PEP 8 - Python's official style guide)
-------------------------------------------------------------------
 - Use 4 spaces per indentation level (never mix tabs and spaces).
 - Variable and function names: snake_case  (user_age, calculate_total)
 - Class names: CamelCase   (BankAccount)
 - Constants: UPPER_CASE    (MAX_SPEED = 100)
 - Keep lines under ~79 characters.
 - Put spaces around operators:  x = a + b   (not x=a+b)
 - Use blank lines to separate functions and logical sections.
 - Choose meaningful names: "age" is better than "a".
 - Imports go at the top of the file.
-------------------------------------------------------------------
"""

# ---------------------------------------------------------------
# DEMO 1: Output with print()
# ---------------------------------------------------------------
print("=== OUTPUT DEMO ===")
print("Hello, World!")                    # simple text
print("Python", "is", "fun")              # multiple items -> separated by spaces
print("2025", "01", "15", sep="-")        # custom separator -> 2025-01-15
print("Loading", end="...")               # no newline at the end
print("done!")                            # continues on the same line
print("Line 1\nLine 2")                   # \n makes a new line
print("Tab\tseparated")                   # \t makes a tab

# ---------------------------------------------------------------
# DEMO 2: Input with input()
# ---------------------------------------------------------------
print("\n=== INPUT DEMO ===")
name = input("What is your name? ")        # always returns a string
age_text = input("How old are you? ")      # still a string, e.g. "20"

age = int(age_text)                        # convert string -> integer
next_year_age = age + 1                    # now we can do maths

# f-string: embed variables directly in the text
print(f"Nice to meet you, {name}!")
print(f"Next year you will be {next_year_age}.")

# Decimal numbers use float()
height = float(input("Your height in metres (e.g. 1.75): "))
print(f"Your height is {height} m")

# ---------------------------------------------------------------
# DEMO 3: A small program combining input, output, comments, style
# ---------------------------------------------------------------
print("\n=== MINI CALCULATOR ===")

# Get two numbers from the user (converted to float for decimals)
first_number = float(input("Enter first number: "))
second_number = float(input("Enter second number: "))

# Calculate results (descriptive names make code self-explanatory)
total = first_number + second_number
product = first_number * second_number

print(f"Sum: {total}")
print(f"Product: {product}")


# ---------------------------------------------------------------
# DEMO 4: Good vs bad style
# ---------------------------------------------------------------
# BAD style (works, but hard to read):
#   x=5;y=10;z=x+y;print(z)
#
# GOOD style (clear names, spacing, one statement per line):
width = 5
height_cm = 10
area = width * height_cm
print(f"\nArea: {area}")


def greet(person_name):
    """Return a greeting message for person_name (this is a docstring)."""
    return f"Hello, {person_name}!"


print(greet(name))
