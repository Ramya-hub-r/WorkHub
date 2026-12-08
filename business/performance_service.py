
from dao.performance_review_dao import PerformanceReviewDAO
from exception.invalid_employee_data_exception import InvalidEmployeeDataException


class PerformanceService:

    def __init__(self):
        self.performance_dao = PerformanceReviewDAO()

    def get_all_reviews(self):
        return self.performance_dao.get_all_performance_reviews()

    def add_review(self, review):

        if review.rating < 1 or review.rating > 5:
            raise InvalidEmployeeDataException(
                "Performance rating must be between 1 and 5"
            )

        if not review.comments:
            raise InvalidEmployeeDataException(
                "Review comments cannot be empty"
            )

        return self.performance_dao.add_performance_review(review)

    def update_review(self, review_id, new_rating, new_comments):

        if new_rating < 1 or new_rating > 5:
            raise InvalidEmployeeDataException(
                "Rating must be between 1 and 5"
            )

        if not new_comments:
            raise InvalidEmployeeDataException(
                "Review comments cannot be empty"
            )

        return self.performance_dao.update_performance_review(
            review_id,
            new_rating,
            new_comments
        )
