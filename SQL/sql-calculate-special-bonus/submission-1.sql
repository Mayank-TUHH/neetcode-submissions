-- Write your query below
select employee_id,
CASE WHEN employee_id%2 != 0 and name not Like 'M%' then salary
ELSE '0'
END as bonus
from employees
order by 1