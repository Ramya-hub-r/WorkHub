from dao.performance_review_dao import PerformanceReviewDAO

review_dao = PerformanceReviewDAO()

reviews = review_dao.get_all_performance_reviews()

test_review = None

for review in reviews:
    if (
        review[1] == 1
        and review[2] == 1
        and str(review[3])[:10] == "2026-12-08"
        and review[5] == "Excellent performance"
    ):
        test_review = review
        break

if test_review:
    review_id = test_review[0]

    result = review_dao.update_performance_review(
        review_id,
        4,
        "Very good performance"
    )

    if result:
        print("Updated Review ID:", review_id)
else:
    print("Test performance review not found!")