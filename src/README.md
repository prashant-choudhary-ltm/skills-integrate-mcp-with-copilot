# Mergington High School Activities API

A super simple FastAPI application that allows students to view and sign up for extracurricular activities.

## Features

- View all available extracurricular activities
- Sign up for activities (teachers only)
- View activity participants without signing in
- Sign in as a teacher to manage sign-ups

## Getting Started

1. Install the dependencies:

   ```
   pip install fastapi uvicorn
   ```

2. Create the local teacher credentials file. First, generate a password hash:

   ```
   cd src
   cp teachers.example.json teachers.json
   python create_teacher_hash.py
   ```

   Add the username and generated hash to `teachers.json`:

   ```json
   {
     "teachers": [
       {
         "username": "teacher",
         "password_hash": "PASTE_THE_GENERATED_HASH_HERE"
       }
     ]
   }
   ```

   `teachers.json` is ignored by Git. Do not commit real teacher credentials or password hashes.

3. Run the application:

   ```
   uvicorn app:app --reload
   ```

4. Open your browser and go to:
   - API documentation: http://localhost:8000/docs
   - Alternative documentation: http://localhost:8000/redoc

## API Endpoints

| Method | Endpoint                                                          | Description                                                         |
| ------ | ----------------------------------------------------------------- | ------------------------------------------------------------------- |
| GET    | `/activities`                                                     | Get all activities with their details and current participant count |
| GET    | `/auth/session`                                                   | Check whether the current browser is signed in as a teacher         |
| POST   | `/auth/login`                                                      | Sign in with a teacher username and password                        |
| POST   | `/auth/logout`                                                     | Sign out the current teacher                                        |
| POST   | `/activities/{activity_name}/signup?email=student@mergington.edu` | Sign up a student (teacher login required)                           |
| DELETE | `/activities/{activity_name}/unregister?email=student@mergington.edu` | Unregister a student (teacher login required)                  |

## Data Model

The application uses a simple data model with meaningful identifiers:

1. **Activities** - Uses activity name as identifier:

   - Description
   - Schedule
   - Maximum number of participants allowed
   - List of student emails who are signed up

2. **Students** - Uses email as identifier:
   - Name
   - Grade level

All data is stored in memory, which means data will be reset when the server restarts.
Teacher passwords are stored as PBKDF2 hashes in the local `teachers.json` file.
Teacher sessions use an HTTP-only cookie and expire after one hour; active sessions
are held in memory and end when the server restarts.
