# Web Application Testing Lab

A small, controlled Flask application for practicing functional testing, negative testing, API testing, request/response inspection, and regression testing.

## Features
- Login workflow with positive and negative scenarios
- User API: list, create, retrieve, delete
- Input validation and useful HTTP status codes
- Postman collection with basic automated assertions
- Pytest regression tests
- Designed to run on `127.0.0.1` only

## Setup (Windows PowerShell)
```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```
Open `http://127.0.0.1:5000`.

If PowerShell blocks activation, use:
```powershell
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe app.py
```

## Run automated tests
In another terminal, activate the environment and run:
```powershell
pytest -v
```

## Import Postman collection
1. Open Postman and choose Import.
2. Select `postman_collection.json`.
3. The collection uses `{{base_url}} = http://127.0.0.1:5000`.
4. Start the Flask app, then run requests individually or use Collection Runner.

## Burp Suite practice (local app only)
1. Open Burp Suite and launch its browser, or configure your browser to use Burp's local proxy.
2. Visit `http://127.0.0.1:5000`.
3. Use Proxy > HTTP history to inspect requests and responses.
4. Send a captured request to Repeater to replay it.
5. Change harmless input values (valid/invalid email, missing fields, incorrect password) and compare responses.
6. Do not test this lab against systems you do not own or have permission to assess.

## Suggested test scenarios

| ID | Scenario | Input | Expected |
|---|---|---|---|
| TC01 | Health check | GET /health | 200, status=ok |
| TC02 | Valid login | Correct demo credentials | 200 |
| TC03 | Invalid password | Wrong password | 401 |
| TC04 | Missing login field | Email only | 400 |
| TC05 | Create valid user | Name + valid email | 201 |
| TC06 | Invalid email | `abc` | 400 |
| TC07 | Duplicate email | Existing email | 409 |
| TC08 | Read unknown user | GET /api/users/999 | 404 |
| TC09 | Delete existing user | DELETE /api/users/1 | 200 |
| TC10 | Unknown route | GET /does-not-exist | 404 |

## Project explanation for interview
"I built a controlled Flask web application testing lab to practice functional and API testing. I tested login and user-management workflows with both positive and negative inputs. I used Postman to send HTTP requests and validate status codes and JSON responses, and Burp Suite to inspect and replay local HTTP requests. I also created Pytest regression tests to rerun scenarios after code changes."

## Important note
This is a learning/demo application, not a production authentication system. It uses in-memory data and a hard-coded demo login. Do not deploy it publicly or use real credentials.
