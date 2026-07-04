# Django HR Workforce Analytics System

A Django-based HR analytics web application with database-backed dashboards, reports, Django ORM analytics, and downloadable CSV reporting.

## Project Overview

This project analyzes employee workforce data using Django, SQLite, and Django ORM. It provides HR KPIs, department analysis, city-wise workforce distribution, attrition tracking, promotion eligibility analysis, and downloadable reports.

## Features

- Django web dashboard
- Django ORM-based analytics
- Employee KPI cards
- Department-wise workforce analysis
- City-wise workforce analysis
- Attrition status tracking
- Promotion eligibility analysis
- Downloadable CSV report
- Django Admin support
- SQLite database integration
- HTML and CSS frontend

## Technologies Used

- Python
- Django
- SQLite
- Pandas
- Faker
- HTML
- CSS
- Django ORM
- Gunicorn
- WhiteNoise
- Render

## How to Run Locally

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python scripts\generate_dataset.py
python manage.py makemigrations
python manage.py migrate
python scripts\load_data.py
python manage.py runserver