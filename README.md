# StudyHub

StudyHub is a web app that helps students organise their academic life in one place. Students can register, log in, manage their courses and assignments, keep a weekly class timetable, and see today's classes and upcoming deadlines on a dashboard.

## Features

- **Registration and login:** students create an account with their name, email and password. Duplicate emails, invalid emails and mismatched passwords are rejected, and academic pages are only available to logged-in students.
- **Courses:** add, view, edit and delete courses (name and course code), with a confirmation step before deleting.
- **Assignments:** add assignments linked to a course with a deadline, edit them, delete them, and mark them as pending or completed. Deadlines in the past are rejected.
- **Timetable:** a weekly class schedule with course, day, start and end time, and room.
- **Dashboard:** today's classes and pending assignments, ordered by the nearest deadline, with overdue ones highlighted.

Each student only sees their own data.

## Tech stack

- Python and Django
- HTML, CSS and JavaScript (Django templates)
- SQLite

## How to run it

You need Python 3 and Git installed.

```powershell
git clone https://github.com/wanjirubriwaruguru-byte/StudyHub.git
cd StudyHub
py -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
py manage.py migrate
py manage.py runserver
```

Then open http://127.0.0.1:8000/ in your browser and register a new account.

On Mac or Linux, use `python3` instead of `py`, and `source venv/bin/activate` instead of `venv\Scripts\activate`.

## Project structure

| Folder | Purpose |
|--------|---------|
| `accounts/` | Registration, login, logout and the dashboard |
| `courses/` | Courses, assignments and the timetable |
| `studyhub/` | Project settings and main URL configuration |

## Development process

The project was planned in Taiga as user stories and built in three sprints, each on its own Git branch and merged into `main` through a pull request.

| Sprint | Work |
|--------|------|
| Sprint 1 | Student registration and authentication |
| Sprint 2 | Course and assignment management |
| Sprint 3 | Weekly timetable and dashboard |

## Future work

- Study task management (create, edit, complete and delete study tasks)
- Show study tasks on the dashboard
- Deploy the app online

## Team

- Marion Kagwe
- Lilian Ndiritu
- Johnstone Macharia
- Bridget Wanjiru