def employee_details(name, emp_id, department, salary):
    details = "Employee Name: " + name
    details += ", Employee ID: " + str(emp_id)
    details += ", Department: " + department
    details += ", Salary: " + str(salary)
    return details

if __name__ == "__main__":
    name = input("Enter Employee Name: ")
    emp_id = int(input("Enter Employee ID: "))
    department = input("Enter Department: ")
    salary = float(input("Enter Salary: "))

    print("\nEmployee Information")
    print(employee_details(name, emp_id, department, salary))
