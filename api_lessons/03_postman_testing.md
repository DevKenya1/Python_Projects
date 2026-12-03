# Lesson 3: Testing the API in Postman

## Before you start

1. In the VS Code terminal, run:

   ```
   python api_lessons/02_api_examples.py
   ```

2. Wait for `Running on http://127.0.0.1:5000`.
3. Leave that terminal open. If you close it, the API stops.
4. Open the Postman **desktop app**.

## How to send a request

1. Click **New** and choose **HTTP** (or click the **+** tab).
2. Choose the method from the dropdown (GET, POST, ...).
3. Type the URL.
4. If the test has a body: click **Body**, select **raw**, then choose **JSON** in the format dropdown. Paste the body.
5. Click **Send**.
6. Check the **status code** and the **response body** at the bottom.

Do the tests **in order**, because some change the data. To start again with fresh data, stop the server (CTRL + C) and run it again.

---

## Test 1: GET the home page

- **GET** `http://127.0.0.1:5000/`
- Expect **200 OK**

```json
{ "message": "Welcome to my first API" }
```

## Test 2: GET all students

- **GET** `http://127.0.0.1:5000/students`
- Expect **200 OK** and a list with Amina and Brian

## Test 3: GET one student

- **GET** `http://127.0.0.1:5000/students/1`
- Expect **200 OK** and only Amina

## Test 4: GET with a filter (query parameter)

- **GET** `http://127.0.0.1:5000/students?course=IT`
- Expect **200 OK** and only the IT students
- Open the **Params** tab: Postman shows `course` and `IT` there. `IT` must be in capital letters.

## Test 5: POST a new student

- **POST** `http://127.0.0.1:5000/students`
- Body (raw, JSON):

```json
{
    "name": "Carol",
    "age": 20,
    "course": "Nursing"
}
```

- Expect **201 Created**. Carol gets `"id": 3` on a freshly started server.
- Run Test 2 again to see Carol in the list.

## Test 6: PUT (replace the whole student)

- **PUT** `http://127.0.0.1:5000/students/1`
- Body:

```json
{
    "name": "Amina Yusuf",
    "age": 26,
    "course": "Computer Science"
}
```

- Expect **200 OK** with the new details

## Test 7: PATCH (change one field)

- **PATCH** `http://127.0.0.1:5000/students/2`
- Body:

```json
{
    "age": 23
}
```

- Expect **200 OK**. Only the age changes; the name and course stay the same.

## Test 8: DELETE a student

- **DELETE** `http://127.0.0.1:5000/students/3`
- Expect **200 OK**

```json
{ "message": "Student deleted" }
```

---

## Now break it on purpose

Errors teach you a lot.

| # | Request | Body | Expected | Why |
|---|---------|------|----------|-----|
| 9 | GET `/students/99` | none | **404** | There is no student 99 |
| 10 | POST `/students` | `{ "name": "David" }` | **400** | age and course are missing |
| 11 | PUT `/students/1` | `{ "age": 30 }` | **400** | PUT needs all the fields |
| 12 | DELETE `/students` | none | **405** | You cannot delete the whole list |
| 13 | GET `/teachers` | none | **404** | That endpoint does not exist |

In the table, put `http://127.0.0.1:5000` before each path.

## Save your work

Click **Save** (CTRL + S) on a request and create a collection called **Students API**. You can then run your requests again any time.

## Common problems

| Problem | Fix |
|---------|-----|
| `Could not send request` or `ECONNREFUSED` | The server is not running. Start it again. |
| POST gives **400** even with all fields | Check that Body is **raw** and **JSON**. Check for a missing quote or an extra comma. |
| **405 Method Not Allowed** | Check the method and URL. PUT, PATCH and DELETE need an id, like `/students/1`. |
| Your changes disappeared | Normal. The data lives in memory and resets when the server restarts, including when you save the Python file. |
| Postman web version cannot reach `127.0.0.1` | Use the desktop app. |

## Your challenge

1. Add an `email` field to the students and test it with POST.
2. Make POST return **400** if `age` is not a number.
3. Add `GET /students/count` that returns how many students there are.
