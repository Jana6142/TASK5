class Book:
    def __init__(self, title, isbn, available):
        self.title = title
        self.__isbn = isbn  # (Private)
        self.available = available
    def get_isbn(self):
        if self.available:
            return self.__isbn
        else:
            return "not available"