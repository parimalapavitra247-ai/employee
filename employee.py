import sys

def employee_details(name, emp_id, dept, salary):
    return f"Name:{name}, ID:{emp_id}, Dept:{dept}, Salary:{salary}"

if __name__ == "__main__":
    name = sys.argv[1]
    emp_id = sys.argv[2]
    dept = sys.argv[3]
    salary = sys.argv[4]

    print(employee_details(name, emp_id, dept, salary))
