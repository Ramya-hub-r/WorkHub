
import pytest

from business.performance_service import PerformanceService
from exception.invalid_employee_data_exception import InvalidEmployeeDataException


class FakePerformanceReviewDAO:

    def get_all_performance_reviews(self):
        return [
            (1, 1, "2026-12-01", 5, "Excellent performance")
        ]

    def update_performance_review(self, review_id, rating, comments):
        return True


@pytest.fixture
def service(monkeypatch):

    monkeypatch.setattr(
        "business.performance_service.PerformanceReviewDAO",
        FakePerformanceReviewDAO
    )

    return PerformanceService()


def test_get_all_reviews(service):

    reviews = service.get_all_reviews()

    assert len(reviews) == 1
    assert reviews[0][3] == 5


def test_invalid_rating(service):

    with pytest.raises(InvalidEmployeeDataException):
        service.update_review(1, 6, "Good performance")


def test_empty_comments(service):

    with pytest.raises(InvalidEmployeeDataException):
        service.update_review(1, 4, "")


def test_valid_review_update(service):

    result = service.update_review(1, 4, "Good performance")

    assert result is True
