# A dictionary containing classes and their students
school = {
    "Class 1": ["John", "Mary", "Peter"],
    "Class 2": ["Jane", "David", "Ann"],
    "Class 3": ["James", "Grace", "Brian"]
}

# Outer loop: go through each class
for class_name, students in school.items():

    print(class_name)

    # Inner loop: go through students in that class
    for student in students:
        print(" -", student)

    # Print a blank line after each class
    print()