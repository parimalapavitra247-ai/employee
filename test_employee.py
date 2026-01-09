from employee import employee_details

def test_case_1():
    assert employee_details("Arun", 101, "IT", 30000) == \
           "Name:Arun, ID:101, Dept:IT, Salary:30000"

def test_case_2():
    assert employee_details("Meena", 102, "HR", 40000) == \
           "Name:Meena, ID:102, Dept:HR, Salary:40000"

def test_case_3():
    assert employee_details("Rahul", 103, "Finance", 50000) == \
           "Name:Rahul, ID:103, Dept:Finance, Salary:50000"

def test_case_4():
    assert employee_details("Priya", 104, "Sales", 35000) == \
           "Name:Priya, ID:104, Dept:Sales, Salary:35000"

def test_case_5():
    assert employee_details("Kiran", 105, "Support", 28000) == \
           "Name:Kiran, ID:105, Dept:Support, Salary:28000"

def test_case_6():
    assert employee_details("Neha", 106, "Admin", 45000) == \
           "Name:Neha, ID:106, Dept:Admin, Salary:45000"

def test_case_7():
    assert employee_details("Suresh", 107, "Logistics", 32000) == \
           "Name:Suresh, ID:107, Dept:Logistics, Salary:32000"

def test_case_8():
    assert employee_details("Ravi", 108, "Production", 38000) == \
           "Name:Ravi, ID:108, Dept:Production, Salary:38000"

def test_case_9():
    assert employee_details("Anita", 109, "Testing", 36000) == \
           "Name:Anita, ID:109, Dept:Testing, Salary:36000"

def test_case_10():
    assert employee_details("Manoj", 110, "Design", 42000) == \
           "Name:Manoj, ID:110, Dept:Design, Salary:42000"

def test_case_11():
    assert employee_details("Deepa", 111, "Security", 25000) == \
           "Name:Deepa, ID:111, Dept:Security, Salary:25000"

def test_case_12():
    assert employee_details("Varun", 112, "R&D", 60000) == \
           "Name:Varun, ID:112, Dept:R&D, Salary:60000"

def test_case_13():
    assert employee_details("Sneha", 113, "Training", 34000) == \
           "Name:Sneha, ID:113, Dept:Training, Salary:34000"

def test_case_14():
    assert employee_details("Nikhil", 114, "Audit", 47000) == \
           "Name:Nikhil, ID:114, Dept:Audit, Salary:47000"

def test_case_15():
    assert employee_details("Pooja", 115, "Marketing", 39000) == \
           "Name:Pooja, ID:115, Dept:Marketing, Salary:39000"
