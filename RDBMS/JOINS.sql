CREATE DATABASE joinLabDB;
USE joinLabDB;
 
 
CREATE TABLE customers (
    customer_id INT PRIMARY KEY,
    customer_name VARCHAR(50),
    city VARCHAR(30)
);
 
 
CREATE TABLE orders (
    order_id INT PRIMARY KEY,
    customer_id INT,
    order_amount INT,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
);
 
 
INSERT INTO customers VALUES
(1, 'Amit', 'Delhi'),
(2, 'Ravi', 'Mumbai'),
(3, 'Neha', 'Chennai'),
(4, 'Meena', 'Bangalore');
 
INSERT INTO customers VALUES(5, 'John', 'Hyderabad');
 
select * from customers;
 
INSERT INTO orders VALUES
(101, 1, 5000),
(102, 2, 8000),
(103, 3, 6000),
(104, 4, 4000);
 
 
select * from orders;

# INNER JOIN

select c.customer_name  , o.order_amount , c.customer_id
from customers c 
INNER JOIN orders o
on c.customer_id = o.customer_id;

# RIGHT JOIN

select c.customer_name , o.order_amount , c.customer_id
from customers c
RIGHT JOIN orders o
on c.customer_id = o.customer_id;

# LEFT JOIN 

select c.customer_name , o.order_amount , c.customer_id , o.order_id
from customers c
LEFT JOIN orders o 
on c.customer_id = o.customer_id;

# UNION
# First RIGHT JOIN THEN LEFT JOIN

select c.customer_name , o.order_amount , c.customer_id , o.order_id
from customers c
RIGHT JOIN orders o
on c.customer_id = o.customer_id

UNION

select c.customer_name , o.order_amount , c.customer_id , o.order_id
from customers c
LEFT JOIN orders o
on c.customer_id = o.customer_id;

# CROSS JOIN  OR SELF JOIN

select c.customer_name , o.order_id
from customers c
CROSS JOIN orders o;



CREATE TABLE employees_2023 (
    emp_id INT,
    emp_name VARCHAR(50)
);
 
CREATE TABLE employees_2024 (
    emp_id INT,
    emp_name VARCHAR(50)
);
 
INSERT INTO employees_2023 VALUES
(1, 'Arun'),
(2, 'Bala'),
(3, 'Chitra');
 
INSERT INTO employees_2024 VALUES
(2, 'Bala'),
(3, 'Chitra'),
(4, 'Divya');
 
-- Intersect Returns only common rows from both queries.

select e1.emp_id , e1.emp_name
from employees_2023 e1
INNER JOIN employees_2024 e2
on e1.emp_id = e2.emp_id;

# UNION combines values from both tables and remove duplicates

select emp_id , emp_name from employees_2023
UNION
select emp_id, emp_name from employees_2024;

# UNION ALL keeps duplicates


select emp_id , emp_name from employees_2023
UNION ALL
select emp_id, emp_name from employees_2024;

-- except - Returns rows from the first table only, excluding common rows.
# USE LEFT JOIN THEn add where condition

select e1.emp_id , e1.emp_name
from employees_2023 e1
LEFT JOIN employees_2024 e2
ON e1.emp_id= e2.emp_id
WHERE e2.emp_id IS NULL;