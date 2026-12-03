# PYTHON OPERATORS
# An operator is a symbol that does a job on values.
# Example: in 5 + 3, the "+" is the operator, and 5 and 3 are the values.

a = 10  # store the number 10 in a variable called a
b = 3   # store the number 3 in a variable called b





# ---------- 1. ARITHMETIC OPERATORS (do math) ----------
print("--- Arithmetic ---")  # show a heading
print(a + b)   # add: 10 + 3 gives 13
print(a - b)   # subtract: 10 - 3 gives 7
print(a * b)   # multiply: 10 * 3 gives 30
print(a / b)   # divide: 10 / 3 gives 3.3333333333333335 (always a decimal)
print(a // b)  # floor divide: divide, then round down, gives 3
print(a % b)   # modulus: the remainder after dividing, gives 1
print(a ** b)  # power: 10 * 10 * 10 gives 1000


# ---------- 2. COMPARISON OPERATORS (answer True or False) ----------
print("--- Comparison ---")  # show a heading
print(a == b)  # is a equal to b? False
print(a != b)  # is a NOT equal to b? True
print(a > b)   # is a greater than b? True
print(a < b)   # is a less than b? False
print(a >= b)  # is a greater than or equal to b? True
print(a <= b)  # is a less than or equal to b? False


# ---------- 3. ASSIGNMENT OPERATORS (change a variable) ----------
print("--- Assignment ---")  # show a heading
score: float = 20.0  # "=" puts 20 into score (": float" means it can also hold decimals)
print(score)   # shows 20
score += 5     # same as score = score + 5
print(score)   # shows 25
score -= 10    # same as score = score - 10
print(score)   # shows 15
score *= 2     # same as score = score * 2
print(score)   # shows 30
score /= 3     # same as score = score / 3
print(score)   # shows 10.0 (dividing gives a decimal)
score //= 3    # same as score = score // 3
print(score)   # shows 3.0
score **= 2    # same as score = score ** 2
print(score)   # shows 9.0
score %= 5     # same as score = score % 5
print(score)   # shows 4.0


# ---------- 4. LOGICAL OPERATORS (join True/False values) ----------
print("--- Logical ---")  # show a heading
has_id = True     # the person has an ID
has_fee = False   # the person has not paid the fee
print(has_id and has_fee)  # "and": True only if BOTH are True, gives False
print(has_id or has_fee)   # "or": True if AT LEAST ONE is True, gives True
print(not has_id)          # "not": flips the value, True becomes False


# ---------- 5. MEMBERSHIP OPERATORS (is it inside?) ----------
print("--- Membership ---")  # show a heading
fruits = ["mango", "banana", "orange"]  # a list of three fruits
print("mango" in fruits)      # is mango in the list? True
print("apple" not in fruits)  # is apple missing from the list? True


# ---------- 6. IDENTITY OPERATORS (is it the same object?) ----------
print("--- Identity ---")  # show a heading
list_one = [1, 2, 3]       # make a list
list_two = list_one        # list_two is another name for the SAME list
list_three = [1, 2, 3]     # a NEW list that only looks the same
print(list_one is list_two)        # same object? True
print(list_one is list_three)      # same object? False
print(list_one == list_three)      # same contents? True
print(list_one is not list_three)  # are they different objects? True
