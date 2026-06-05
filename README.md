# Accuknox Django Trainee Assignment

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

---

## Installation & Setup

### Step 1: Extract ZIP File

Extract the project ZIP file to your desired location.

### Step 2: Open Terminal in Project Folder

```bash
cd path\to\accuknox_assignment
Step 3: Create Virtual Environment
bash
python -m venv venv
Step 4: Activate Virtual Environment
Windows:

bash
venv\Scripts\activate
Mac/Linux:

bash
source venv/bin/activate
Step 5: Install Django
bash
pip install django
Step 6: Run Migrations
bash
python manage.py makemigrations signals_app
python manage.py migrate
Step 7: Run Tests
bash
python manage.py test_signals
Project Structure
text
accuknox_assignment/
├── manage.py
├── accuknox_assignment/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── signals_app/
    ├── models.py              # TestModel
    ├── rectangle.py           # Topic 2: Rectangle Class
    ├── signals_q1.py          # Question 1: Synchronous Signals
    ├── signals_q2.py          # Question 2: Same Thread Signals
    ├── signals_q3.py          # Question 3: Same Transaction Signals
    ├── apps.py                # App configuration
    └── management/
        └── commands/
            └── test_signals.py  # Test runner
File Mapping
Question / Topic	File
Topic 2: Rectangle Class	signals_app/rectangle.py
Question 1: Synchronous Signals	signals_app/signals_q1.py
Question 2: Same Thread Signals	signals_app/signals_q2.py
Question 3: Same Transaction Signals	signals_app/signals_q3.py
Test Runner (All Tests)	signals_app/management/commands/test_signals.py
Running the Tests
Run All Tests
bash
python manage.py test_signals


Questions & Answers
Question 1: By default are Django signals executed synchronously or asynchronously?
Answer: Synchronously

The signal handler uses time.sleep(5). The main code waits 5 seconds for the signal to complete before continuing.

Question 2: Do Django signals run in the same thread as the caller?
Answer: Yes, same thread

Both main code and signal handler print the same thread ID and thread name.

Question 3: By default do Django signals run in the same database transaction as the caller?
Answer: Yes, same transaction

When a transaction is rolled back, objects created both in the main code and inside the signal handler are discarded together.