class InvalidEmployeeDataException(Exception):

    def __init__(self, message="Invalid employee data"):
        super().__init__(message)