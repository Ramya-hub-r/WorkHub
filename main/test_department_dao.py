from dao.department_dao import DepartmentDAO

department_dao = DepartmentDAO()

departments = department_dao.get_all_departments()

print("\n===== DEPARTMENT DETAILS =====")

for department in departments:
    print("Department ID:", department[0])
    print("Department Name:", department[1])
    print("Plant ID:", department[2])
    print("-----------------------------")

print("Total Departments:", len(departments))