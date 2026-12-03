# PYTHON EXPRESSIONS
# An expression is any piece of code that Python can work out into ONE value.
# Example: 2 + 3 is an expression, and its value is 5.


# ---------- 1. SIMPLE EXPRESSIONS ----------
print("--- Simple ---")  # show a heading
print(7)      # a single value is already an expression, shows 7
print(2 + 3)  # Python works out 2 + 3, shows 5


# ---------- 2. ARITHMETIC EXPRESSIONS (the result is a number) ----------
print("--- Arithmetic ---")  # show a heading
price = 50                # the price of one book
quantity = 4              # how many books we are buying
total = price * quantity  # work out 50 * 4 and store the answer in total
print(total)              # shows 200


# ---------- 3. ORDER OF OPERATIONS (what happens first?) ----------
# First brackets (), then power **, then * / // %, and last + -
print("--- Order ---")  # show a heading
print(2 + 3 * 4)        # multiply first: 2 + 12 gives 14
print((2 + 3) * 4)      # brackets first: 5 * 4 gives 20
print(2 * 3 ** 2)       # power first: 2 * 9 gives 18
print(20 - 5 + 2)       # same level, so go left to right: 15 + 2 gives 17


# ---------- 4. STRING EXPRESSIONS (the result is text) ----------
print("--- String ---")  # show a heading
first_name = "Amina"                  # store a first name
greeting = "Hello, " + first_name     # "+" joins two pieces of text
print(greeting)                       # shows Hello, Amina
print("Ha" * 3)                       # "*" repeats text, shows HaHaHa


# ---------- 5. COMPARISON EXPRESSIONS (the result is True or False) ----------
print("--- Comparison ---")  # show a heading
age = 25           # store an age
print(age >= 18)   # is age 18 or more? True
print(age == 30)   # is age exactly 30? False


# ---------- 6. LOGICAL EXPRESSIONS (join several questions) ----------
print("--- Logical ---")  # show a heading
marks = 72                         # a student's marks
attendance = 80                    # the student's attendance in percent
print(marks >= 50 and attendance >= 75)  # both are true, so True
print(marks >= 90 or attendance >= 75)   # one is true, so True
print(not marks >= 50)                   # marks >= 50 is True, "not" makes it False


# ---------- 7. MIXING NUMBER TYPES ----------
print("--- Mixed types ---")  # show a heading
result = 5 + 2.5     # whole number + decimal number
print(result)        # shows 7.5
print(type(result))  # shows <class 'float'>, which means decimal number
# Text and numbers cannot be joined with "+", so change the number to text first
print("Age: " + str(age))  # str() turns 25 into "25", shows Age: 25
print(f"Age: {age}")       # an f-string puts the value inside the {} brackets
