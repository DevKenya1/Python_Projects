# Python Projects: Beginner Lessons

A collection of small, heavily commented Python scripts written while learning the language. The code starts with variables and operators and builds up to a working REST API with Flask that you test in Postman.

Every file is meant to be read and run. The comments explain **what** each line does and **why**, so the files double as study notes.

---

## Table of Contents

1. [Language and Tools](#language-and-tools)
2. [Project Structure](#project-structure)
3. [Getting Started](#getting-started)
4. [File-by-File Guide](#file-by-file-guide)
   - [variables.py](#variablespy)
   - [age.py](#agepy)
   - [operators.py](#operatorspy)
   - [expressions.py](#expressionspy)
   - [input_output_comments_style.py](#input_output_comments_stylepy)
   - [api_lessons/01_api_explained.py](#api_lessons01_api_explainedpy)
   - [api_lessons/02_api_examples.py](#api_lessons02_api_examplespy)
   - [api_lessons/03_postman_testing.md](#api_lessons03_postman_testingmd)
5. [Suggested Learning Order](#suggested-learning-order)
6. [Concepts Covered](#concepts-covered)
7. [API Endpoint Reference](#api-endpoint-reference)
8. [Troubleshooting](#troubleshooting)
9. [Practice Challenges](#practice-challenges)

---

## Language and Tools

| Item | Details |
|------|---------|
| **Language** | Python 3 (100% Python, plus one Markdown guide) |
| **Style guide** | [PEP 8](https://peps.python.org/pep-0008/) |
| **Third-party library** | [Flask](https://flask.palletsprojects.com/) (only for `02_api_examples.py`) |
| **Standard library** | `json` (used in `01_api_explained.py`) |
| **API testing tool** | [Postman](https://www.postman.com/) desktop app |
| **Editor** | VS Code |

Everything except the Flask lesson runs on plain Python with nothing to install.

---

## Project Structure

```
Python_Beginners/
├── .gitignore                       # Ignores __pycache__/ and *.pyc
├── README.md                        # This file
├── variables.py                     # Variables, data types, type()
├── age.py                           # if / else decision
├── operators.py                     # All 6 operator families
├── expressions.py                   # Expressions and order of operations
├── input_output_comments_style.py   # print(), input(), comments, PEP 8
└── api_lessons/
    ├── 01_api_explained.py          # API theory + CRUD with a plain list
    ├── 02_api_examples.py           # A real Flask REST API
    └── 03_postman_testing.md        # Step-by-step Postman test guide
```

---

## Getting Started

### 1. Check that Python is installed

```
python --version
```

On Windows you can also use `py --version`. You need Python 3.

### 2. Clone the repository

```
git clone https://github.com/DevKenya1/Python_Projects.git
cd Python_Projects
```

### 3. Run any lesson

```
python variables.py
python operators.py
python api_lessons/01_api_explained.py
```

### 4. Install Flask (only for the API server lesson)

```
pip install flask
```

---

## File-by-File Guide

### `variables.py`

**Topic:** creating variables and checking their data types.

- Creates six variables: `name` (text), `age` (whole number), `height` (decimal), `is_student` (True/False), `phone_number` and `hostel` (both text).
- Prints each variable with `print()`.
- Uses `type()` to show each value's data type: `str`, `int`, `float` or `bool`.
- Shows that a phone number is stored as **text** (`"0796070811"`), not a number, because we never do maths on it and a leading zero would be lost.

**Run:** `python variables.py`

---

### `age.py`

**Topic:** making a decision with `if` / `else`.

- Sets `age = 18`.
- Prints `you can vote` if the age is 18 or more, otherwise `you cannot vote`.
- A tiny first example of **conditional logic** and **indentation** as part of Python's syntax.

**Run:** `python age.py`

---

### `operators.py`

**Topic:** the symbols that do a job on values. Uses `a = 10` and `b = 3` throughout.

| # | Family | Operators | What it shows |
|---|--------|-----------|---------------|
| 1 | Arithmetic | `+  -  *  /  //  %  **` | Add, subtract, multiply, divide (always a decimal), floor divide, remainder, power |
| 2 | Comparison | `==  !=  >  <  >=  <=` | Each one answers `True` or `False` |
| 3 | Assignment | `=  +=  -=  *=  /=  //=  **=  %=` | Shorthand for updating a variable. `score` is chained from 20.0 down to 4.0 |
| 4 | Logical | `and  or  not` | Combine or flip `True`/`False` values (ID and fee example) |
| 5 | Membership | `in  not in` | Check whether an item is inside a list |
| 6 | Identity | `is  is not` | Same **object** vs same **contents** (`is` vs `==`) |

**Key idea in the identity section:** `list_one is list_three` is `False` even though both lists hold `[1, 2, 3]`. They are two separate objects that look the same, so `==` is `True` but `is` is `False`.

**Run:** `python operators.py`

---

### `expressions.py`

**Topic:** an expression is any code Python can work out into **one value**.

| Section | Concept | Example |
|---------|---------|---------|
| 1 | Simple expressions | `7`, `2 + 3` |
| 2 | Arithmetic expressions | `price * quantity` gives `200` |
| 3 | **Order of operations** | `2 + 3 * 4` = 14, `(2 + 3) * 4` = 20, `2 * 3 ** 2` = 18 |
| 4 | String expressions | `"Hello, " + name`, `"Ha" * 3` gives `HaHaHa` |
| 5 | Comparison expressions | `age >= 18` gives `True` |
| 6 | Logical expressions | `marks >= 50 and attendance >= 75` |
| 7 | Mixing types | `5 + 2.5` gives a `float`; `str()` and f-strings to join text and numbers |

**Order of operations used by Python (highest first):** brackets `()`, power `**`, then `* / // %`, then `+ -`. Operators at the same level run left to right.

**Run:** `python expressions.py`

---

### `input_output_comments_style.py`

**Topic:** talking to the user, documenting code, and writing it cleanly.

This file opens with a large docstring that works as a mini-tutorial, then has four runnable demos.

| Demo | What it covers |
|------|----------------|
| 1. Output | `print()` with several items, `sep=` (custom separator), `end=` (custom ending), `\n` (new line) and `\t` (tab) |
| 2. Input | `input()` always returns a **string**; convert with `int()` and `float()`; f-strings to embed values |
| 3. Mini calculator | Reads two numbers and prints their sum and product |
| 4. Good vs bad style | Meaningful names and spacing; defines a `greet()` function with a docstring |

**PEP 8 rules summarised in the file:**

- 4 spaces per indentation level (never mix tabs and spaces)
- `snake_case` for variables and functions, `CamelCase` for classes, `UPPER_CASE` for constants
- Keep lines under about 79 characters
- Spaces around operators (`x = a + b`)
- Imports at the top of the file
- Comments should explain **why**, not just **what**

> This script is **interactive**. It stops and waits for you to type answers in the terminal.

**Run:** `python input_output_comments_style.py` (on Windows: `py input_output_comments_style.py`)

---

### `api_lessons/01_api_explained.py`

**Topic:** what an API is, with no server or internet needed.

**Theory in the comments:**

- **Restaurant analogy:** you (client) talk to the waiter (API), who talks to the kitchen (server).
- **Anatomy of a request:** method, URL, headers, body.
- **URL breakdown:** `http://127.0.0.1:5000/students/1` = protocol + address + port + path (the endpoint).
- **HTTP methods and CRUD:**

| Method | CRUD | Meaning |
|--------|------|---------|
| `GET` | Read | Give me data |
| `POST` | Create | Add something new |
| `PUT` | Update | Replace the **whole** item |
| `PATCH` | Update | Change **part** of an item |
| `DELETE` | Delete | Remove an item |

- **JSON vs Python dictionary:** `true/false/null` vs `True/False/None`, double quotes only, no trailing comma.
- **Status codes:** `200` OK, `201` Created, `400` Bad Request, `401` Unauthorized, `403` Forbidden, `404` Not Found, `405` Method Not Allowed, `500` Internal Server Error.

**Code:** a Python list of student dictionaries pretends to be the server. It demonstrates GET, POST, PUT, PATCH and DELETE on that list, then uses the built-in `json` module: `json.dumps()` (Python to JSON text) and `json.loads()` (JSON text back to Python).

**Run:** `python api_lessons/01_api_explained.py`

---

### `api_lessons/02_api_examples.py`

**Topic:** a real, working REST API built with Flask.

- **Data store:** an in-memory list of students (`id`, `name`, `age`, `course`). It **resets** every time the server restarts.
- **Helpers:** `find_student(id)` looks a student up; `read_body()` safely reads the JSON the client sent and returns `None` if it is missing or not a JSON object.
- **Validation:** POST and PUT check that `name`, `age` and `course` are present and return `400` if not. The server, not the client, chooses the `id`.
- **Path parameters:** `<int:student_id>` captures the number in `/students/2`.
- **Query parameters:** `/students?course=IT` filters the list.
- **Status codes:** `200`, `201`, `400`, `404`.
- **Debug mode:** `app.run(debug=True, port=5000)` auto-restarts on save. For learning only, never for a live site.

**Run:**

```
pip install flask
python api_lessons/02_api_examples.py
```

Wait for `Running on http://127.0.0.1:5000`, keep the terminal open, and press `CTRL + C` to stop.

---

### `api_lessons/03_postman_testing.md`

**Topic:** a hands-on guide to testing the Flask API in Postman.

- **Setup:** start the server, then open the Postman **desktop app** (the web version cannot reach `127.0.0.1`).
- **8 happy-path tests:** home page, get all, get one, filter by course, create, replace, patch, delete.
- **5 deliberate failure tests:** these trigger `404`, `400` and `405`.
- **Saving:** keep your requests in a Postman collection called **Students API**.
- **Troubleshooting table** and **three challenges** (see below).

---

## Suggested Learning Order

1. `variables.py`
2. `age.py`
3. `operators.py`
4. `expressions.py`
5. `input_output_comments_style.py`
6. `api_lessons/01_api_explained.py`
7. `api_lessons/02_api_examples.py`
8. `api_lessons/03_postman_testing.md`

---

## Concepts Covered

| Area | Concepts |
|------|----------|
| **Basics** | Variables, data types (`str`, `int`, `float`, `bool`), `type()` |
| **Operators** | Arithmetic, comparison, assignment, logical, membership, identity |
| **Expressions** | Order of operations, string and logical expressions, type mixing |
| **Control flow** | `if` / `else` |
| **I/O** | `print()` (`sep`, `end`), `input()`, type conversion, f-strings |
| **Code quality** | Comments, docstrings, PEP 8 naming and spacing |
| **Data structures** | Lists, dictionaries |
| **Functions** | `def`, `return`, helper functions |
| **Web / APIs** | HTTP methods, status codes, JSON, endpoints, path and query parameters, validation, Flask routes |
| **Tooling** | Postman, VS Code terminal, `pip` |

---

## API Endpoint Reference

Base URL: `http://127.0.0.1:5000`

| Method | Endpoint | Body | Success | Errors |
|--------|----------|------|---------|--------|
| GET | `/` | none | `200` welcome message | none |
| GET | `/students` | none | `200` list of students | none |
| GET | `/students?course=IT` | none | `200` filtered list | none |
| GET | `/students/<id>` | none | `200` one student | `404` not found |
| POST | `/students` | `name`, `age`, `course` | `201` new student | `400` missing fields |
| PUT | `/students/<id>` | `name`, `age`, `course` | `200` updated student | `400` missing fields, `404` not found |
| PATCH | `/students/<id>` | any of `name`, `age`, `course` | `200` updated student | `400` no JSON object, `404` not found |
| DELETE | `/students/<id>` | none | `200` `{"message": "Student deleted"}` | `404` not found |

**Example POST body**

```json
{
    "name": "Carol",
    "age": 20,
    "course": "Nursing"
}
```

**Starting data**

```json
[
    { "id": 1, "name": "Amina", "age": 25, "course": "IT" },
    { "id": 2, "name": "Brian", "age": 22, "course": "Business" }
]
```

---

## Troubleshooting

| Problem | Fix |
|---------|-----|
| `python` is not recognised | On Windows try `py` instead of `python` |
| `ModuleNotFoundError: No module named 'flask'` | Run `pip install flask` |
| `ECONNREFUSED` or "Could not send request" in Postman | The Flask server is not running. Start it again |
| POST returns `400` even with all fields | Set Body to **raw** and **JSON**; check for a missing quote or extra comma |
| `405 Method Not Allowed` | Check the method and URL. PUT, PATCH and DELETE need an id like `/students/1` |
| Data disappeared | Normal. It is stored in memory and resets on every restart or file save |
| Port 5000 already in use | Stop the other program, or change `port=5000` in the script |

---

## Practice Challenges

From the Postman lesson:

1. Add an `email` field to students and test it with POST.
2. Make POST return `400` if `age` is not a number.
3. Add `GET /students/count` that returns how many students there are.

Ideas to extend the basics:

- Change `age.py` to ask the user for their age with `input()`.
- Add an `elif` to `age.py` for a "senior citizen" message.
- Turn the mini calculator into a function that also does subtraction and division.
- Save students to a JSON file so data survives a server restart.

---

## Author

**DevKenya1**, learning Python step by step.
