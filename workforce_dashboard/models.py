from django.db import models


class Employee(models.Model):
    employee_name = models.CharField(max_length=150)
    gender = models.CharField(max_length=20)
    age = models.IntegerField()
    department = models.CharField(max_length=100)
    job_role = models.CharField(max_length=150)
    city = models.CharField(max_length=100)
    joining_date = models.DateField()
    salary = models.FloatField()
    performance_rating = models.IntegerField()
    job_satisfaction = models.IntegerField()
    overtime = models.CharField(max_length=10)
    attrition = models.CharField(max_length=10)
    years_at_company = models.IntegerField()
    promotion_eligible = models.CharField(max_length=10)

    def __str__(self):
        return self.employee_name