# Accuknox Django Trainee Assignment

## Prerequisites

- Python 3.8 or higher
- pip (Python Package Manager)

---

# Installation & Setup

## Step 1: Extract ZIP File

Extract the project ZIP file to your desired location.

## Step 2: Open Terminal in Project Folder

```bash
cd path\to\accuknox_assignment
```

## Step 3: Create Virtual Environment

```bash
python -m venv venv
```

## Step 4: Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

### Mac/Linux

```bash
source venv/bin/activate
```

## Step 5: Install Django

```bash
pip install django
```

## Step 6: Run Migrations

```bash
python manage.py makemigrations signals_app
python manage.py migrate
```

## Step 7: Run Tests

```bash
python manage.py test_signals
```

---

# Project Structure

```text
accuknox_assignment/
├── manage.py
├── accuknox_assignment/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── signals_app/
    ├── models.py                    # TestModel
    ├── rectangle.py                 # Topic 2: Rectangle Class
    ├── signals_q1.py                # Question 1: Synchronous Signals
    ├── signals_q2.py                # Question 2: Same Thread Signals
    ├── signals_q3.py                # Question 3: Same Transaction Signals
    ├── apps.py                      # App Configuration
    └── management/
        └── commands/
            └── test_signals.py      # Test Runner
```

---

# File Mapping

| Question / Topic | File |
|-----------------|------|
| Topic 2: Rectangle Class | `signals_app/rectangle.py` |
| Question 1: Synchronous Signals | `signals_app/signals_q1.py` |
| Question 2: Same Thread Signals | `signals_app/signals_q2.py` |
| Question 3: Same Transaction Signals | `signals_app/signals_q3.py` |
| Test Runner (All Tests) | `signals_app/management/commands/test_signals.py` |

---

# Running the Tests

## Run All Tests

```bash
python manage.py test_signals
```

---

# Questions & Answers

## Question 1

### By default, are Django signals executed synchronously or asynchronously?

**Answer:** Synchronously

### Proof

The signal handler uses:

```python
time.sleep(5)
```

The main execution waits for the signal handler to complete before continuing. Since the program pauses for 5 seconds, it confirms that Django signals execute synchronously by default.

---

## Question 2

### Do Django signals run in the same thread as the caller?

**Answer:** Yes, they run in the same thread.

### Proof

Both the main code and the signal handler print:

- Thread ID
- Thread Name

The output shows identical values for both, proving that the signal handler executes within the same thread as the caller.

---

## Question 3

### By default, do Django signals run in the same database transaction as the caller?

**Answer:** Yes, they run in the same transaction.

### Proof

A transaction is started and both:

1. An object created in the main code
2. An object created inside the signal handler

are saved within that transaction.

When the transaction is rolled back, both objects are removed from the database, demonstrating that Django signals execute within the same database transaction as the caller by default.

---

# Conclusion

| Question | Answer |
|-----------|---------|
| Are Django signals synchronous by default? | ✅ Yes |
| Do Django signals run in the same thread as the caller? | ✅ Yes |
| Do Django signals run in the same database transaction as the caller? | ✅ Yes |

The assignment demonstrates through practical tests that Django signals are executed synchronously, within the same thread, and within the same database transaction by default.
