class employee:

    def __init__(self,employee_id,name,department,salary):
        self.employee_id=employee_id
        self.name=name
        self.department=department
        self.salary=salary

    def increase_salary(self,amount):
       current_salary=self.salary
       print("salary increase by ",amount," amount")
       updated_salary=current_salary+amount
       self.salary=updated_salary
       print("new salary after increase:",self.salary)

    def decrease_salary(self,amount):
        current_salary=self.salary
        print("salary decrease by ",amount," amount")
        updated_salary=current_salary-amount
        self.salary=updated_salary
        print("new salary after decrease:",self.salary)

    def change_department(self,new_department):
       current_dept=self.department
       print("old department:",current_dept)
       print("new department:",new_department)
       self.department=new_department
      
       


       

