# =====================================================================
# LESSON 1: WHAT IS AN API?
# =====================================================================
# API = Application Programming Interface.
# It is a way for one program to talk to another program.
#
# Think of a restaurant:
#   You (the CLIENT)      -> Postman, a browser, a mobile app
#   Waiter (the API)      -> takes your order and brings back the answer
#   Kitchen (the SERVER)  -> does the work and keeps the data
#
# You never walk into the kitchen. You only talk to the waiter.
#
# The client sends a REQUEST. The server sends back a RESPONSE.


# =====================================================================
# PARTS OF A REQUEST
# =====================================================================
# 1. METHOD  -> WHAT you want to do (GET, POST, ...)
# 2. URL     -> WHERE you want to do it
# 3. HEADERS -> extra information, e.g. "I am sending JSON"
# 4. BODY    -> the data you are sending (mostly POST, PUT, PATCH)
#
# Breaking down a URL:
#
#   http://127.0.0.1:5000/students/1
#
#   http://        -> the protocol (the language they speak)
#   127.0.0.1      -> the server address (this one means "my own computer")
#   5000           -> the port (the "door number" on that computer)
#   /students/1    -> the path: from the students, give me number 1
#
# The path where you reach something is called an ENDPOINT.


# =====================================================================
# THE HTTP METHODS
# =====================================================================
# Most apps do four things with data, called CRUD:
#
#   METHOD   CRUD      MEANING                   EXAMPLE
#   ------   ------    -----------------------   --------------------
#   GET      Read      Give me data              GET    /students
#   POST     Create    Add something new         POST   /students
#   PUT      Update    Replace the WHOLE item    PUT    /students/1
#   PATCH    Update    Change PART of an item    PATCH  /students/1
#   DELETE   Delete    Remove an item            DELETE /students/1
#
# GET    : only reads. It should never change anything. No body needed.
# POST   : sends a body. Sending it twice usually creates TWO items.
# PUT    : send ALL the fields, because the old item is replaced.
# PATCH  : send ONLY the fields you want to change.
# DELETE : removes the item. Usually no body.


# =====================================================================
# JSON: THE FORMAT APIs USE
# =====================================================================
# JSON looks almost like a Python dictionary:
#
#   {
#       "name": "Amina",
#       "age": 25,
#       "is_student": true
#   }
#
# Differences from Python:
#   - JSON writes true / false     (Python writes True / False)
#   - JSON writes null             (Python writes None)
#   - JSON needs "double quotes"   (Python accepts ' or ")
#   - JSON allows NO comma after the last item


# =====================================================================
# STATUS CODES: HOW THE SERVER SAYS WHAT HAPPENED
# =====================================================================
#   2xx = success
#       200 OK                 -> it worked
#       201 Created            -> something new was made
#
#   4xx = the CLIENT made a mistake
#       400 Bad Request        -> the data you sent is wrong or missing
#       401 Unauthorized       -> you need to log in
#       403 Forbidden          -> you are not allowed
#       404 Not Found          -> that thing does not exist
#       405 Method Not Allowed -> this URL does not accept that method
#
#   5xx = the SERVER made a mistake
#       500 Internal Server Error -> the server code crashed


# =====================================================================
# EXAMPLES: pretend we are the server
# =====================================================================
# No internet or server yet. We use a Python list to understand what
# each method does to the data.
# Run this file:  python api_lessons/01_api_explained.py

import json   # built into Python, used to work with JSON

students = [
    {"id": 1, "name": "Amina", "age": 25},
    {"id": 2, "name": "Brian", "age": 22},
]

students = [
    {"id": 1, "name": "Brian", "age": 22},
    {"id": 2, "name": "David", "age": 22},
]

# GET: read the data
print("--- GET all students ---")
print(students)

print("--- GET one student ---")
print(students[0])     # lists start counting at 0

# POST: add a new item
print("--- POST a new student ---")
new_student = {"id": 3, "name": "Carol", "age": 20}
students.append(new_student)
print(students)

# PUT: replace the whole item
print("--- PUT (replace student 1) ---")
students[0] = {"id": 1, "name": "Amina Yusuf", "age": 26}
print(students[0])

# PATCH: change only one part
print("--- PATCH (change only Brian's age) ---")
students[1]["age"] = 23
print(students[1])

# DELETE: remove an item
print("--- DELETE student 3 ---")
students.remove(new_student)
print(students)

# JSON: turn Python data into JSON text, and back again
print("--- Python to JSON ---")
person = {"name": "Amina", "is_student": True, "hostel": None}
json_text = json.dumps(person)
print(json_text)       # notice: true and null

print("--- JSON to Python ---")
back_to_python = json.loads(json_text)
print(back_to_python)  # notice: True and None

# NEXT: open 02_api_examples.py to build a REAL API.
