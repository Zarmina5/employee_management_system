import employees
import file_handler

def add_employees():
    employees_data=file_handler.load_employees()
    print("ADDING EMLOYEE:")
    print("ADD INFORMATION:")
    employee_id=int(input("EMPLOYEE ID:"))
    for records in employees_data:
        if employee_id==records["employee_id"]:
            print("     THIS ID ALREADY EXIST       ") 
            return
    name=input("NAME:")
    department=input("DEPARTMENT:")
    salary=int(input("SALARY:"))
    new_employee=employees.employee(employee_id,name,department,salary)
    # we will need a dict here because json cant save objects because its a text file
    #  The dictionary is simply a format that JSON knows how to write into a file 
    employee_records={
        "employee_id":new_employee.employee_id,
        "name":new_employee.name,
        "department":new_employee.department,
        "salary":new_employee.salary
    }
    employees_data.append(employee_records)
    file_handler.save_employees(employees_data)
    print("employees data added successfully!")


def display_employees():
    data=file_handler.load_employees()
    if len(data)==0:
        print(" EMPTY... NO EMPLOYEES")
    else:   
        for records in data:
            print("===================================")
            print("EMPLOYEE ID:",records["employee_id"])
            print("NAME:",records["name"])
            print("DEPARTMENT:",records["department"])
            print("SALARY:",records["salary"])
            print("=================================")

def search_employees():
    data=file_handler.load_employees()
    found=False
    print("SEARCHING FOR AN EMPLOYEE!!")
    print("===========================")
    e_id=int(input("enter the employee id:"))
    for records in data:
        if e_id==records["employee_id"]:
            found=True
            print("EMPLOYEE ID IS FOUND")
            print("_____________________")
            print("EMPLOYEE ID:",records["employee_id"])
            print("NAME:",records["name"])
            print("DEPARTMENT:",records["department"])
            print("SALARY:",records["salary"])
            print("=================================")
            return
    if not found:
        print("ID NOT FOUND")

def update_employee():
    # this data is the list 
    data=file_handler.load_employees()
    found=False
    e_id=int(input("enter the employee id:"))

    # Outer loop:"the employee I'm editing"
# i is the dict inside the list
    for i in data:
     if e_id==i["employee_id"]:
         found=True
         print("ID FOUNDED")

        #  Take the employee stored in the dictionary(i) and make an Employee object(new employee) that represents the same employee.
         new_employee = employees.employee(
          i["employee_id"],
          i["name"],
           i["department"],
          i["salary"]
     )

         choice=-1
         while choice!=6:
             print("WHAT DO YOU WANT TO CHANGE:")
             print("1.ID")
             print("2.NAME")
             print("3.DEPRTMENT")
             print('4.INCREASING SALARY BY SPECIFIC AMOUNT')
             print("5.DECREASING SALARY BY SPECIFIC AMOUNT")
             print("6.EXIT")
             choice=int(input("ENTER YOUR CHOICE AND WHEN YOU WANT TO EXIT PRESS 6!"))

             if choice==1:
                 print("UPDATING ID")
                 print("===========")
                 new_id=int(input("NEW EMPOYEE ID:"))

                #  Inner loop:records = "every employee I'm checking for duplicates"
                 for records in data:
                     if new_id==records["employee_id"]:
                         print("ID ALREADY EXIT")
                         print("======--=======")
                         return
                 i["employee_id"]=new_id
                 print("UPDATION IS SUCCESSFULL")
                 file_handler.save_employees(data)
             elif choice==2:
                 print("UPDATING NAME")
                 print("===--==-===-=")
                 new_name=input("ENTER NAME:")
                 i["name"]=new_name
                 print("UPDATION IS SUCCESSFULL:)")
                 print("-------------------------")
                 file_handler.save_employees(data)
                
             elif choice==3:
               print("UPDATING DEPARTMENT")
               print("===--==-===-=")
               new_dept=input("ENTER DEPARTMENT NAME:")
               new_employee.change_department(new_dept)
               i["department"]=new_employee.department
               print("UPDATION IS SUCCESSFULL:)")
               print("-------------------------")
               file_handler.save_employees(data)
              
             elif choice==4:
                  print("UPDATING SALARY")
                  print("===--==-===-=")
                  amount = int(input("ENTER AMOUNT TO INCREASE:"))
                  new_employee.increase_salary(amount)
                  i["salary"]=new_employee.salary
                  print("UPDATION IS SUCCESSFULL:)")
                  print("-------------------------")
                  file_handler.save_employees(data)
             elif choice==5:
              print("UPDATING SALARY")
              print("===--==-===-=")
              amount = int(input("ENTER AMOUNT TO DECREASE:"))
              new_employee.decrease_salary(amount)
              i["salary"]=new_employee.salary
              print("UPDATION IS SUCCESSFULL:)")
              print("-------------------------")
              file_handler.save_employees(data)
             elif choice==6:
                 print("EXISTING UPDATINF MENU....")
                 print("===========================")
                 break
             else:
                 print("invalid choise enter")
    else:
          print("ID doesn't exist.")

def delete_employee():
    data=file_handler.load_employees()

    print("DELETING EMPLOYEES RECORD")
    print("========================--")
    e_id=int(input("ENTER EMPLOYEE ID OF THE EMPLOYEE YOU WANT TO DELETE:"))
    print("      ========================================================")
    for records in data:
        if e_id==records["employee_id"]:
            data.remove(records)
            file_handler.save_employees(data)
            print("DELETION SUCCESSFULL!")
            return
    print("ID NOT FOUNDED")
        
         
     


                
             


                    


    






