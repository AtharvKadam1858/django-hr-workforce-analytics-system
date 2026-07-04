SELECT COUNT(*) AS total_employees
FROM workforce_dashboard_employee;

SELECT department, COUNT(*) AS employee_count
FROM workforce_dashboard_employee
GROUP BY department
ORDER BY employee_count DESC;

SELECT city, COUNT(*) AS employee_count
FROM workforce_dashboard_employee
GROUP BY city
ORDER BY employee_count DESC;