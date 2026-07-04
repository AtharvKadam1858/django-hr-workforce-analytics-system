import csv
import os
import random
from faker import Faker

fake = Faker("en_IN")
random.seed(42)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)

departments = ["IT", "Sales", "Marketing", "Finance", "HR", "Operations", "Data Analytics"]

job_roles = {
    "IT": ["Software Engineer", "System Analyst", "IT Support"],
    "Sales": ["Sales Executive", "Account Manager", "Business Development"],
    "Marketing": ["Marketing Executive", "SEO Analyst", "Content Strategist"],
    "Finance": ["Financial Analyst", "Accountant", "Finance Executive"],
    "HR": ["HR Executive", "Recruiter", "HR Manager"],
    "Operations": ["Operations Executive", "Process Analyst", "Operations Manager"],
    "Data Analytics": ["Data Analyst", "BI Analyst", "Reporting Analyst"],
}

employees = []

for employee_id in range(1, 1001):
    department = random.choice(departments)
    performance_rating = random.randint(1, 5)

    employees.append([
        employee_id,
        fake.name(),
        random.choice(["Male", "Female"]),
        random.randint(21, 58),
        department,
        random.choice(job_roles[department]),
        random.choice(["Pune", "Mumbai", "Delhi", "Bengaluru", "Hyderabad", "Chennai"]),
        fake.date_between(start_date="-8y", end_date="-30d"),
        random.randint(25000, 180000),
        performance_rating,
        random.randint(1, 5),
        random.choice(["Yes", "No"]),
        random.choices(["Yes", "No"], weights=[18, 82])[0],
        random.randint(0, 8),
        "Yes" if performance_rating >= 4 and random.random() > 0.35 else "No",
    ])

with open(os.path.join(DATA_DIR, "employees.csv"), "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow([
        "employee_id", "employee_name", "gender", "age", "department",
        "job_role", "city", "joining_date", "salary", "performance_rating",
        "job_satisfaction", "overtime", "attrition", "years_at_company",
        "promotion_eligible"
    ])
    writer.writerows(employees)

print("Django HR workforce dataset generated successfully.")