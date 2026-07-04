CREATE TABLE workforce_dashboard_employee (
    id INTEGER PRIMARY KEY,
    employee_name VARCHAR(150),
    gender VARCHAR(20),
    age INTEGER,
    department VARCHAR(100),
    job_role VARCHAR(150),
    city VARCHAR(100),
    joining_date DATE,
    salary REAL,
    performance_rating INTEGER,
    job_satisfaction INTEGER,
    overtime VARCHAR(10),
    attrition VARCHAR(10),
    years_at_company INTEGER,
    promotion_eligible VARCHAR(10)
);