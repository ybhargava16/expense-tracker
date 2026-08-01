# Smart Expense Tracker

A REST API for managing personal expenses, built with FastAPI.

## Features

- Add an expense (title, amount, category, date)
- View all expenses
- Filter expenses by category
- Calculate total expenses (overall and by category)
- Delete an expense

## Tech Stack

- Python 3.13
- FastAPI
- Uvicorn (ASGI server)
- Pytest (testing)

## Installation

1. Clone this repository:
```bash
   git clone https://github.com/ybhargava16/expense-tracker.git
   cd expense-tracker
```

2. Create and activate a virtual environment:
```bash
   python -m venv venv
   venv\Scripts\activate
```
   (On Mac/Linux: `source venv/bin/activate`)

3. Install dependencies:
```bash
   pip install -r requirements.txt
```

## Running the Server

```bash
uvicorn src.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`

Interactive API docs (Swagger UI): `http://127.0.0.1:8000/docs`

## Running Tests

```bash
pytest
```

## API Endpoints

| Method | Endpoint                    | Description                        |
|--------|------------------------------|-------------------------------------|
| GET    | `/`                          | Health check                       |
| POST   | `/expenses`                  | Add a new expense                  |
| GET    | `/expenses`                  | View all expenses                  |
| GET    | `/expenses?category=Food`    | Filter expenses by category        |
| GET    | `/expenses/total`            | Get overall total and totals by category |
| DELETE | `/expenses/{id}`             | Delete an expense by id            |

## Storage

Expense data is stored in a local JSON file (`expenses_data.json`), created automatically in the project root the first time the server runs. No database is required.

## Notes

- See `AI_NOTES.md` for details on how AI tools were used in building this project.