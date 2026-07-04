import os
import sys
import django
import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "hr_analytics_project.settings")
django.setup()

from workforce_dashboard.models import Employee

DATA_FILE = os.path.join(BASE_DIR, "data", "employees.csv")

Employee.objects.all().delete()

employees_df = pd.read_csv(DATA_FILE)

for _, row in employees_df.iterrows():
    Employee.objects.create(
        id=row["employee_id"],
        employee_name=row["employee_name"],
        gender=row["gender"],
        age=int(row["age"]),
        department=row["department"],
        job_role=row["job_role"],
        city=row["city"],
        joining_date=row["joining_date"],
        salary=float(row["salary"]),
        performance_rating=int(row["performance_rating"]),
        job_satisfaction=int(row["job_satisfaction"]),
        overtime=row["overtime"],
        attrition=row["attrition"],
        years_at_company=int(row["years_at_company"]),
        promotion_eligible=row["promotion_eligible"]
    )

print("Django HR workforce data loaded successfully.")