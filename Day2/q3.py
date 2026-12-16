# Q3: Load emp_hdr.csv as dataframe. Do following operations using pandasql.
#     A. Display emps with sal between 1500 and 2000 in descending order of salary.
#     B. Display all emps in sorted order of deptno in asc, job in asc, and sal in desc order.
#     C. Display jobwise number of employees, total salary, average salary, maximum salary, and minimum salary.

import pandasql as ps
import pandas as pd

emp = pd.read_csv(r'C:\Users\Athrav\OneDrive\Documents\sunbeam\Day2\emp_hdr.csv')

def execute_query(q):
    return ps.sqldf(q, {'emp': emp})

query1 = 'SELECT * FROM emp WHERE sal BETWEEN 1500 AND 2000 ORDER BY sal DESC;'
query2 = 'SELECT * FROM emp ORDER BY deptno ASC, job ASC, sal DESC;'
query3 = 'SELECT job, COUNT(*) AS no_of_employees, SUM(sal) AS total_salary, AVG(sal) AS average_salary, MAX(sal) AS maximum_salary, MIN(sal) AS minimum_salary FROM emp GROUP BY job;'

print(execute_query(query1))
print(execute_query(query2))
print(execute_query(query3))