import json

def load_employees():
    file=open("employees.json","r")
    employee_load=json.load(file)
    file.close()
    return employee_load


def save_employees(employees):
    file=open("employees.json","w")
    json.dump(employees,file,indent=5)
    file.close()
    