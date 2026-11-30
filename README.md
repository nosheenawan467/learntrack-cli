# LearnTrack – Personal Learning Manager

**Track your learning. Manage your goals. Measure your progress.**

LearnTrack is a Python-based command-line application designed to help users organize their learning activities. It allows users to manage courses, divide them into topics, create tasks, track task completion and monitor their overall learning progress.

The application uses PostgreSQL to store data and provides a simple command-line interface for managing learning activities.

## Features

- **Course Management:** Add and view learning courses.
- **Topic Management:** Organize topics under their respective courses.
- **Task Management:** Create, view and delete learning tasks.
- **Task Status Tracking:** Update tasks as Pending, In Progress or Completed.
- **Dashboard:** View task statistics and overall completion percentage.
- **Search:** Find tasks by title, topic, course or status.
- **CSV Export:** Export task records into a CSV report.
- **Input Validation:** Validate required fields, IDs and dates.

## Technologies Used

- Python
- PostgreSQL
- Psycopg
- python-dotenv
- SQL
- Visual Studio Code
- Git and GitHub

## Project Structure

```text
learntrack-cli/
│
├── database/
│   └── schema.sql
│
├── reports/
├── screenshots/
│
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── db.py
│   ├── models.py
│   ├── services.py
│   ├── cli.py
│   └── validators.py
│
├── main.py
├── requirements.txt
├── README.md
├── .env.example
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/nosheenawan467/learntrack-cli
cd learntrack-cli
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root using `.env.example` as a template.

Add your PostgreSQL credentials:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=learntrack_db
DB_USER=postgres
DB_PASSWORD=your_password_here
```

### 5. Create the database

Create a PostgreSQL database named `learntrack_db`, then execute the SQL script in `database/schema.sql`.

### 6. Run the application

```bash
python main.py
```

## Database Design

LearnTrack uses three relational database tables:

| Table | Purpose |
|---|---|
| courses | Stores course information |
| topics | Stores topics associated with courses |
| tasks | Stores tasks associated with topics |

Primary keys and foreign keys maintain relationships between the tables.

## Learning Outcomes

This project provides practical experience with:

- Python fundamentals and functions
- Object-oriented programming
- PostgreSQL database connectivity
- SQL CRUD operations
- Relational database design
- SQL JOIN and aggregate queries
- Exception handling and input validation
- CSV file handling
- Modular Python application development

## Future Improvements

- Course and topic editing and deletion
- More detailed progress reports
- Task deadline reminders
- Improved reporting and filtering

## Author

**Nosheen Afzal**

Computer Science | Python | PostgreSQL | Web Development
