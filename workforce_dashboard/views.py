import csv

from django.db.models import Avg, Count
from django.http import HttpResponse
from django.shortcuts import render

from .models import Employee


def dashboard(request):
    employees = Employee.objects.all()

    total_employees = employees.count()
    avg_salary = employees.aggregate(avg=Avg("salary"))["avg"] or 0
    avg_performance = employees.aggregate(avg=Avg("performance_rating"))["avg"] or 0
    avg_satisfaction = employees.aggregate(avg=Avg("job_satisfaction"))["avg"] or 0

    attrition_count = employees.filter(attrition="Yes").count()
    attrition_rate = (attrition_count / total_employees * 100) if total_employees else 0

    department_data = (
        employees
        .values("department")
        .annotate(employee_count=Count("id"), avg_salary=Avg("salary"))
        .order_by("-employee_count")
    )

    city_data = (
        employees
        .values("city")
        .annotate(employee_count=Count("id"))
        .order_by("-employee_count")
    )

    attrition_data = (
        employees
        .values("attrition")
        .annotate(employee_count=Count("id"))
    )

    promotion_data = (
        employees
        .values("promotion_eligible")
        .annotate(employee_count=Count("id"))
    )

    context = {
        "total_employees": total_employees,
        "avg_salary": round(avg_salary, 2),
        "avg_performance": round(avg_performance, 2),
        "avg_satisfaction": round(avg_satisfaction, 2),
        "attrition_rate": round(attrition_rate, 2),
        "department_data": department_data,
        "city_data": city_data,
        "attrition_data": attrition_data,
        "promotion_data": promotion_data,
    }

    return render(request, "workforce_dashboard/dashboard.html", context)


def reports(request):
    department_data = (
        Employee.objects
        .values("department")
        .annotate(
            employee_count=Count("id"),
            avg_salary=Avg("salary"),
            avg_performance=Avg("performance_rating"),
            avg_satisfaction=Avg("job_satisfaction")
        )
        .order_by("-employee_count")
    )

    return render(
        request,
        "workforce_dashboard/reports.html",
        {"department_data": department_data}
    )


def download_report(request):
    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = (
        'attachment; filename="django_hr_workforce_report.csv"'
    )

    writer = csv.writer(response)
    writer.writerow([
        "Department",
        "Employee Count",
        "Average Salary",
        "Average Performance",
        "Average Satisfaction"
    ])

    department_data = (
        Employee.objects
        .values("department")
        .annotate(
            employee_count=Count("id"),
            avg_salary=Avg("salary"),
            avg_performance=Avg("performance_rating"),
            avg_satisfaction=Avg("job_satisfaction")
        )
        .order_by("-employee_count")
    )

    for row in department_data:
        writer.writerow([
            row["department"],
            row["employee_count"],
            round(row["avg_salary"], 2),
            round(row["avg_performance"], 2),
            round(row["avg_satisfaction"], 2),
        ])

    return response