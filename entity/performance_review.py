class PerformanceReview:
    def __init__(self, review_id, employee_id, reviewer_id,
                 review_date, rating, comments):

        self.review_id = review_id
        self.employee_id = employee_id
        self.reviewer_id = reviewer_id
        self.review_date = review_date
        self.rating = rating
        self.comments = comments

    def display_performance_review(self):
        print("Review ID:", self.review_id)
        print("Employee ID:", self.employee_id)
        print("Reviewer ID:", self.reviewer_id)
        print("Review Date:", self.review_date)
        print("Rating:", self.rating)
        print("Comments:", self.comments)