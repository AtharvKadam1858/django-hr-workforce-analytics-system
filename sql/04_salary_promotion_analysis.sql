SELECT
    department,
    ROUND(AVG(salary), 2) AS average_salary,
    ROUND(AVG(performance_rating), 2) AS average_performance,
    ROUND(AVG(job_satisfaction), 2) AS average_satisfaction
FROM workforce_dashboard_employee
GROUP BY department
ORDER BY average_salary DESC;

SELECT
    department,
    COUNT(*) AS promotion_eligible_employees
FROM workforce_dashboard_employee
WHERE promotion_eligible = 'Yes'
GROUP BY department
ORDER BY promotion_eligible_employees DESC;