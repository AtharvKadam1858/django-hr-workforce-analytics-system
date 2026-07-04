SELECT
    attrition,
    COUNT(*) AS employee_count,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM workforce_dashboard_employee), 2) AS percentage
FROM workforce_dashboard_employee
GROUP BY attrition;

SELECT
    department,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END) AS attrition_count,
    ROUND(SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS attrition_rate
FROM workforce_dashboard_employee
GROUP BY department
ORDER BY attrition_rate DESC;