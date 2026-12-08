from dao.performance_review_dao import PerformanceReviewDAO

review_dao = PerformanceReviewDAO()

reviews = review_dao.get_all_performance_reviews()

print("\n===== PERFORMANCE REVIEW DETAILS =====")

for review in reviews:
    print("Review ID:", review[0])
    print("Employee ID:", review[1])
    print("Reviewer ID:", review[2])
    print("Review Date:", review[3])
    print("Rating:", review[4])
    print("Comments:", review[5])
    print("------------------------------------")

print("Total Performance Reviews:", len(reviews))