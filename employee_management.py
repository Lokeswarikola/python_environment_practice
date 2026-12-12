class Employee:
    company = "TCS"

    def __init__(self, emp_id, name, department, salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.salary = salary

    def display_details(self):
        print("emp_id:", self.emp_id)
        print("name:", self.name)
        print("department:", self.department)
        print("salary:", self.salary)
        print("company:", self.company)


    def annual_salary(self):
        return self.salary * 12
        
emp1 = Employee(101, "Rahul", "IT", 40000)
emp2 = Employee(102, "Priya", "HR", 35000)

emp1.display_details()
emp2.display_details()

print(emp1.annual_salary())
print(emp2.annual_salary())
      