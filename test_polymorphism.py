from employee import employee
from developer import developer
from manager import manager

employees =[
    Employee(101, "john","johnexample.com")
    Developer(201, "peter","peter@example.com", "python"),
    Manager(301,"david", "david@example.com", 5)
]

for employee in employees
    print(employee.display_details())