# Web Application Testing Lab

A small, controlled Flask application built for practicing **functional testing**, **negative testing**, **API testing**, **HTTP request/response inspection**, and **regression testing** locally.

---

## Overview

This lab provides a minimal web UI and REST API running strictly on `127.0.0.1:5000` with in-memory storage, clear HTTP status codes, and input validation—ideal for hands-on QA and API testing practice with **Pytest**, **Postman**, and **Burp Suite**.

> **Note:** This is a learning/demo application—not a production authentication system. It uses in-memory state and hard-coded demo credentials (`tester@example.com` / `Test@123`) and is intended for local testing only.

---

## Features

- **Web Test UI (`/`):** Interactive forms to exercise login, user creation, and user listing directly from the browser.
- **Login & User Management API:** JSON endpoints with validation for content type (`415`), malformed/missing fields (`400`), invalid credentials (`401`), missing resources (`404`), and duplicate emails (`409`).
- **Automated Regression Suite:** 9 Pytest test cases covering positive and negative API scenarios.
- **Postman Collection:** Pre-configured requests and assertions in `web_application_testing_lab/postman_collection.json`.
- **Burp Suite Ready:** Designed for safe local traffic interception and request replay.

---

## Project Structure

```text
Web_Application_Testing_Lab/
├── .gitignore
├── README.md
└── web_application_testing_lab/
    ├── app.py                   # Flask app & REST endpoints
    ├── postman_collection.json  # Postman collection with basic assertions
    ├── requirements.txt         # Flask & pytest dependencies
    ├── README.md                # Lab walkthrough & suggested scenarios
    └── tests/
        └── test_api.py          # Pytest regression test suite
```

---

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` | Interactive HTML test page |
| `GET` | `/health` | Health check (`200 OK`) |
| `POST` | `/api/login` | Authenticate with demo credentials |
| `GET` | `/api/users` | List all users |
| `POST` | `/api/users` | Create a new user |
| `GET` | `/api/users/<id>` | Retrieve a user by ID |
| `DELETE` | `/api/users/<id>` | Delete a user by ID |

---

## Quick Start (Windows PowerShell)

```powershell
cd web_application_testing_lab
py -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000` in your browser.

### Run Automated Tests

```powershell
cd web_application_testing_lab
pytest -v
```

### Postman Setup

1. Open Postman and click **Import**.
2. Select `web_application_testing_lab/postman_collection.json`.
3. Ensure the Flask app is running at `http://127.0.0.1:5000` (`{{base_url}}`).
4. Run individual requests or execute the full suite via **Collection Runner**.

---

## Test Scenarios Covered

| ID | Scenario | Expected Status |
|---|---|---|
| TC01 | Health check (`GET /health`) | `200` |
| TC02 | Valid login (`tester@example.com` / `Test@123`) | `200` |
| TC03 | Invalid password | `401` |
| TC04 | Missing login field | `400` |
| TC05 | Create valid user | `201` |
| TC06 | Invalid email format | `400` |
| TC07 | Duplicate email | `409` |
| TC08 | Read unknown user (`GET /api/users/999`) | `404` |
| TC09 | Delete existing user (`DELETE /api/users/1`) | `200` |
| TC10 | Unknown route | `404` |
