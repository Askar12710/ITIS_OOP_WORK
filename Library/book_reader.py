AVAILABLE = "available"
LOANED = "loaned"
RESERVED = "reserved"

class Book:
    def __init__(self, isbn, title, status = AVAILABLE ):
        self.isbn=isbn
        self.title = title
        self.status = status

    def mark_as_loaned(self ):
        if self.status != AVAILABLE:
            raise ValueError(f"книга {self.isbn} недоступна для выдачи" )
        self.status = LOANED

    def mark_as_available(self ):
        self.status = AVAILABLE


class Reader:
    def __init__(self, reader_id, limit = 5 ):
        self.id = reader_id
        self.limit = limit
        self.borrowed_books = {}

    def can_borrow(self) :
        return len(self.borrowed_books ) < self.limit

    def add_loan(self, isbn, due_date, renewals_count = 0):
        if not self.can_borrow():
            raise ValueError("превышен лимит книг" )
        if isbn in self.borrowed_books:
            raise ValueError("книга уже взята этим читателем")
        self.borrowed_books[isbn] = {
            "due_date": due_date,
            "renewals": renewals_count ,
        }

    def remove_loan(self, isbn ):
        if isbn not in self.borrowed_books:
            raise ValueError("у читателя нет такой книги")
        return self.borrowed_books.pop(isbn )

    def has_book(self, isbn ) :
        return isbn in self.borrowed_books