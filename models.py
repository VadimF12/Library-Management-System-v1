class Book:
    def __init__(self, book_id, title, author, year, total_copies, available_copies):
        self.id = book_id
        self.title = title
        self.author = author
        self.year = year
        self.total = total_copies
        self.available = available_copies

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "author": self.author,
            "year": self.year,
            "total_copies": self.total,
            "available_copies": self.available
        }

class Reader:
    def __init__(self, reader_id, name, phone, email):
        self.id = reader_id
        self.name = name
        self.phone = phone
        self.email = email

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "phone": self.phone,
            "email": self.email
        }

class Loan:
    def __init__(self, loan_id, reader_id, book_id, date_issue, date_due, date_return=None):
        self.id = loan_id
        self.reader = reader_id
        self.book = book_id
        self.d_issue = date_issue
        self.d_due = date_due
        self.d_return = date_return

    def to_dict(self):
        return {
            "id": self.id,
            "reader_id": self.reader,
            "book_id": self.book,
            "date_issue": self.d_issue,
            "date_due": self.d_due,
            "date_return": self.d_return
        }