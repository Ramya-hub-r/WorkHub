from dao.department_dao import DepartmentDAO

department_dao = DepartmentDAO()

departments = department_dao.get_all_departments()

test_department = None

for department in departments:
    if department[1] == "HR Testing Department":
        test_department = department
        break

if test_department:
    department_id = test_department[0]

    result = department_dao.delete_department(department_id)

    if result:
        print("Deleted Department ID:", department_id)
else:
    print("HR Testing Department not found!")