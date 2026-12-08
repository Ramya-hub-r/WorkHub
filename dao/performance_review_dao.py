from util.db_connection import DBConnection


class PerformanceReviewDAO:

    def add_performance_review(self, review):
        connection = DBConnection.get_connection()

        if connection is None:
            return False

        try:
            cursor = connection.cursor()

            query = """
                INSERT INTO PerformanceReview
                (EmployeeID, ReviewerID, ReviewDate,
                 Rating, Comments)
                VALUES (?, ?, ?, ?, ?)
            """

            cursor.execute(query, (
                review.employee_id,
                review.reviewer_id,
                review.review_date,
                review.rating,
                review.comments
            ))

            connection.commit()
            print("Performance review added successfully!")
            return True

        except Exception as e:
            connection.rollback()
            print("Error:", e)
            return False

        finally:
            connection.close()

    def get_all_performance_reviews(self):
        connection = DBConnection.get_connection()

        if connection is None:
            return []

        try:
            cursor = connection.cursor()
            cursor.execute("SELECT * FROM PerformanceReview")
            reviews = cursor.fetchall()
            return reviews

        except Exception as e:
            print("Error:", e)
            return []

        finally:
            connection.close()

    def update_performance_review(self, review_id, new_rating, new_comments):
        connection = DBConnection.get_connection()

        if connection is None:
            return False

        try:
            cursor = connection.cursor()

            query = """
            UPDATE PerformanceReview
            SET Rating = ?, Comments = ?
            WHERE ReviewID = ?
            """

            cursor.execute(query, (
            new_rating,
            new_comments,
            review_id
            ))

            connection.commit()

            if cursor.rowcount > 0:
                print("Performance review updated successfully!")
                return True
            else:
                print("Performance review not found!")
                return False

        except Exception as e:
            connection.rollback()
            print("Error:", e)
            return False

        finally:
            connection.close()

    def delete_performance_review(self, review_id):
        connection = DBConnection.get_connection()

        if connection is None:
            return False

        try:
            cursor = connection.cursor()

            query = """
            DELETE FROM PerformanceReview
            WHERE ReviewID = ?
            """

            cursor.execute(query, (review_id,))
            connection.commit()

            if cursor.rowcount > 0:
                print("Performance review deleted successfully!")
                return True
            else:
                print("Performance review not found!")
                return False

        except Exception as e:
            connection.rollback()
            print("Error:", e)
            return False

        finally:
            connection.close()