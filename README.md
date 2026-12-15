# Task 4 – REST API with Flask

A simple REST API that manages user data (CRUD operations) built with **Python** and **Flask**. Users are stored in an in-memory dictionary, so data resets whenever the server restarts.

## Features
- GET, POST, PUT and DELETE routes for users
- JSON responses with proper HTTP status codes (200, 201, 400, 404, 409)
- Input validation (name and email required, valid email, no duplicate emails)
- Tested with curl and unit tests (pytest)

## Project Structure
```
├── app.py              # Flask application
├── requirements.txt    # Dependencies
├── test_app.py         # Unit tests
├── carol.json          # Sample body for POST
├── alice.json          # Sample body for PUT
├── screenshots/        # API test screenshots
└── README.md
```

## API Endpoints

| Method | Route          | Description     | Success | Errors        |
|--------|----------------|-----------------|---------|---------------|
| GET    | `/users`       | List all users  | 200     | –             |
| GET    | `/users/<id>`  | Get one user    | 200     | 404           |
| POST   | `/users`       | Create a user   | 201     | 400, 409      |
| PUT    | `/users/<id>`  | Update a user   | 200     | 400, 404, 409 |
| DELETE | `/users/<id>`  | Delete a user   | 200     | 404           |

Example user:
```json
{"id": 1, "name": "Alice", "email": "alice@example.com"}
```

## How to Run

1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
2. Start the server:
   ```
   python app.py
   ```
3. The API runs at `http://127.0.0.1:5000`

## Testing with curl (Windows PowerShell)

```
curl.exe http://127.0.0.1:5000/users
curl.exe http://127.0.0.1:5000/users/1
curl.exe -i -X POST http://127.0.0.1:5000/users -H "Content-Type: application/json" -d "@carol.json"
curl.exe -i -X PUT http://127.0.0.1:5000/users/1 -H "Content-Type: application/json" -d "@alice.json"
curl.exe -i -X DELETE http://127.0.0.1:5000/users/2
curl.exe -i http://127.0.0.1:5000/users/999
```

## Run Unit Tests
```
pip install pytest
pytest -q
```

## Screenshots
| Test | Screenshot |
|------|------------|
| GET all users | `screenshots/get-all.png` |
| GET one user | `screenshots/get-one.png` |
| POST (create) | `screenshots/post.png` |
| PUT (update) | `screenshots/put.png` |
| DELETE | `screenshots/delete.png` |
| 404 error | `screenshots/404-error.png` |

## What I Learned
- How REST APIs and HTTP methods (GET, POST, PUT, DELETE) work
- Creating Flask routes and reading JSON with `request.get_json()`
- Returning JSON responses with correct status codes
- Testing an API using curl
