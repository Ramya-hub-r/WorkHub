from business.performance_service import PerformanceService
from exception.invalid_employee_data_exception import InvalidEmployeeDataException

service = PerformanceService()

print("===== PERFORMANCE SERVICE TEST =====")

# Test invalid rating
try:
    service.update_review(1, 8, "Excellent work")

except InvalidEmployeeDataException as e:
    print("Validation Test Passed:", e)

# Test retrieving reviews
reviews = service.get_all_reviews()

print("Total Performance Reviews:", len(reviews))