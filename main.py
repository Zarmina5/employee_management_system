import employees
import operations
import file_handler

choose=-1

while choose!=6:
    print("DISPLAYING MENU....")
    print("SELECT FROM THE FOLLOWING:")
    print("1.ADD EMPLOYEE RECORDS")
    print("2.DISPLAY ALL EMPLOYEES")
    print("3.SEARCH EMPLOYEE RECORDS")
    print("4.UPDATE EMPLOYEE RECORDS")
    print("5.DELETE EMPLOYEE RECORDS")
    print("6.EXIT")
    choose=int(input("CHOOSE:"))



    if choose==1:
        operations.add_employees()
    elif choose==2:
        operations.display_employees()
    elif choose==3:
        operations.search_employees()
    elif choose==4:
        operations.update_employee()
    elif choose==5:
        operations.delete_employee()
    elif choose==6:
        print("EXISTING THE MENU....")
        break
    else:
        print("INVALID CHOICE ENTER")
    
