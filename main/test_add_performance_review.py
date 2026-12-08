from entity.performance_review import PerformanceReview
from dao.performance_review_dao import PerformanceReviewDAO

review = PerformanceReview(
    0,
    1,
    1,
    "2026-12-08",
    5,
    "Excellent performance"
)

review_dao = PerformanceReviewDAO()

result = review_dao.add_performance_review(review)

if result:
    print("New performance review inserted successfully!")