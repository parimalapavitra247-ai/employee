from employee import employee_details

def test_case_1():
    assert employee_details("Arun", 101, "IT", 30000) == \
           "Employee Name: Arun, Employee ID: 101, Department: IT, Salary: 30000"

def test_case_2():
    assert employee_details("Meena", 102, "HR", 40000) == \
           "Employee Name: Meena, Employee ID: 102, Department: HR, Salary: 40000"

def test_case_3():
    assert employee_details("Rahul", 103, "Finance", 50000) == \
           "Employee Name: Rahul, Employee ID: 103, Department: Finance, Salary: 50000"

def test_case_4():
    assert employee_details("Priya", 104, "Sales", 35000) == \
           "Employee Name: Priya, Employee ID: 104, Department: Sales, Salary: 35000"

def test_case_5():
    assert employee_details("Kiran", 105, "Support", 28000) == \
           "Employee Name: Kiran, Employee ID: 105, Department: Support, Salary: 28000"

def test_case_6():
    assert employee_details("Neha", 106, "Admin", 45000) == \
           "Employee Name: Neha, Employee ID: 106, Department: Admin, Salary: 45000"

def test_case_7():
    assert employee_details("Suresh", 107, "Logistics", 32000) == \
           "Employee Name: Suresh, Employee ID: 107, Department: Logistics, Salary: 32000"

def test_case_8():
    assert employee_details("Ravi", 108, "Production", 38000) == \
           "Employee Name: Ravi, Employee ID: 108, Department: Production, Salary: 38000"

def test_case_9():
    assert employee_details("Anita", 109, "Testing", 36000) == \
           "Employee Name: Anita, Employee ID: 109, Department: Testing, Salary: 36000"

def test_case_10():
    assert employee_details("Manoj", 110, "Design", 42000) == \
           "Employee Name: Manoj, Employee ID: 110, Department: Design, Salary: 42000"

def test_case_11():
    assert employee_details("Deepa", 111, "Security", 25000) == \
           "Employee Name: Deepa, Employee ID: 111, Department: Security, Salary: 25000"

def test_case_12():
    assert employee_details("Varun", 112, "R&D", 60000) == \
           "Employee Name: Varun, Employee ID: 112, Department: R&D, Salary: 60000"

def test_case_13():
    assert employee_details("Sneha", 113, "Training", 34000) == \
           "Employee Name: Sneha, Employee ID: 113, Department: Training, Salary: 34000"

def test_case_14():
    assert employee_details("Nikhil", 114, "Audit", 47000) == \
           "Employee Name: Nikhil, Employee ID: 114, Department: Audit, Salary: 47000"

def test_case_15():
    assert employee_details("Pooja", 115, "Marketing", 39000) == \
           "Employee Name: Pooja, Employee ID: 115, Department: Marketing, Salary: 39000"
