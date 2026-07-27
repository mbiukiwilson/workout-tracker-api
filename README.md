# Workout Tracker API

A simple RESTful Workout Tracker API built with **Flask**, **SQLAlchemy**, and **SQLite**. This project allows users to create workouts, manage exercises, and assign exercises to workouts using a many-to-many relationship.

## Project Description

This project was developed to practice building RESTful APIs using Flask and SQLAlchemy. Users can create workouts, manage exercises, and assign exercises to workouts while maintaining proper database relationships.

The project demonstrates:

- RESTful API development with Flask
- SQLAlchemy ORM
- SQLite database integration
- CRUD operations
- Data validation using SQLAlchemy validators
- One-to-many and many-to-many relationships

---

## Technologies Used

- Python 3
- Flask
- Flask SQLAlchemy
- Flask Migrate
- Flask Marshmallow
- SQLite
- SQLAlchemy

---

## Project Structure

```
workout-tracker-api/
│
├── server/
│   ├── app.py
│   ├── config.py
│   ├── extensions.py
│   ├── models.py
│   ├── routes.py
│   ├── schemas.py
│   ├── seed.py
│   ├── workout.db
│   ├── migrations/
│   └── requirements.txt
│
└── README.md
```

---

## Features

- Create workouts
- View all workouts
- Delete workouts
- Create exercises
- View all exercises
- Delete exercises
- Assign exercises to workouts
- Nested JSON responses
- Input validation
- SQLite database storage

---

## Database Models

### Workout

- id
- title
- date

### Exercise

- id
- name
- muscle_group

### WorkoutExercise

- id
- workout_id
- exercise_id
- sets
- reps
- duration

---

## Installation

### Clone the repository

```bash
git clone https://github.com/mbiukiwilson/workout-tracker-api.git
```

### Navigate into the project

```bash
cd workout-tracker-api/server
```

### Create a virtual environment

```bash
python3 -m venv .venv
```

### Activate the virtual environment

Linux/macOS

```bash
source .venv/bin/activate
```

Windows

```bash
.venv\Scripts\activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## Database Setup

Run database migrations:

```bash
flask db upgrade
```

Seed the database:

```bash
python seed.py
```

---

## Running the Application

Start the Flask server:

```bash
python app.py
```

The API will run at:

```
http://127.0.0.1:5000
```

---

## API Endpoints

### Home

| Method | Endpoint |
|--------|----------|
| GET | `/` |

### Workouts

| Method | Endpoint |
|--------|----------|
| GET | `/workouts` |
| POST | `/workouts` |
| DELETE | `/workouts/<id>` |

### Exercises

| Method | Endpoint |
|--------|----------|
| GET | `/exercises` |
| POST | `/exercises` |
| DELETE | `/exercises/<id>` |

### Workout Exercises

| Method | Endpoint |
|--------|----------|
| POST | `/workouts/<workout_id>/exercises` |

---

## Sample Requests

### Create a Workout

```json
{
  "title": "Upper Body Workout",
  "date": "2026-07-30"
}
```

### Create an Exercise

```json
{
  "name": "Bench Press",
  "muscle_group": "Chest"
}
```

### Add an Exercise to a Workout

```json
{
  "exercise_id": 1,
  "sets": 4,
  "reps": 10
}
```

---

## Testing

The API can be tested using:

- Postman
- Thunder Client
- Browser (GET requests)

Example:

```
GET http://127.0.0.1:5000/workouts
```

---

## Future Improvements

- Update workout information
- Update exercise information
- User authentication
- Search workouts by date
- Filter exercises by muscle group
- React frontend integration

---

## Repository

GitHub Repository:

**https://github.com/mbiukiwilson/workout-tracker-api**

---

## Author

**Wilson Mbiuki**

GitHub: https://github.com/mbiukiwilson

---

## License

This project was created for educational purposes as part of learning Flask, SQLAlchemy, and REST API development.