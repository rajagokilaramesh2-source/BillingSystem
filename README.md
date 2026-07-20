# Billing System

## Features

- Customer Billing
- Multiple Products
- GST Calculation
- Stock Management
- Invoice Generation
- Email Invoice
- Denomination Calculation
- Purchase History
- Django Admin

---

## Installation

Clone Project

```
git clone <project-url>
```

Create Virtual Environment

```
python -m venv mybillvenv
```

Activate

Windows

```
mybillvenv\Scripts\activate
```

Linux

```
source venv/bin/activate
```

Install Packages

```
pip install -r requirements.txt
```

Run Migration

```
python manage.py makemigrations

python manage.py migrate
```

Create Superuser

```
python manage.py createsuperuser
```

Run Server

```
python manage.py runserver
```

Run Background Tasks

```
python manage.py process_tasks
```

---

## Admin

http://127.0.0.1:8000/admin

---

## Default Denominations

500

200

100

50

20

10

5

2

1

---

## Sample Products

Laptop

Mouse

Keyboard

Monitor

Pendrive

---

## Technologies

Python

Django

SQLite

HTML

CSS

JavaScript

Django Background Tasks

---

## Assumptions

Tax is applied per product.

Stock is reduced after billing.

Invoice is emailed asynchronously.

Balance denominations are returned using available shop denominations.