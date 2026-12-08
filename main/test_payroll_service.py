from business.payroll_service import PayrollService

service = PayrollService()

print("===== PAYROLL SERVICE TEST =====")

result = service.calculate_employee_hours(1)

print("Employee ID:", result["employee_id"])
print("Total Working Hours:", result["total_hours"])
print("Total Overtime Hours:", result["total_overtime"])

payroll = service.calculate_payroll(
    60000,
    result["total_overtime"]
)

print("\n===== PAYROLL DETAILS =====")
print("Basic Salary:", payroll["basic_salary"])
print("Overtime Pay:", payroll["overtime_pay"])
print("Total Pay:", payroll["total_pay"])