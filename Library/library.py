from datetime import date

from Library.book_reader import Book, Reader
from loan_policy import LoanPolicy
from Library.penalty_calculator import PenaltyCalculator


class Library:
    def __init__(self):
        self.policy = LoanPolicy()
        self.penalties = PenaltyCalculator()

    def borrow_book(self, reader: Reader, book: Book) -> date:
        due_date = self.policy.calculate_due_date(date.today())
        book.mark_as_loaned()

        try:
            reader.add_loan(book.isbn, due_date)
        except ValueError:
            book.mark_as_available()
            raise

        return due_date

    def return_book(self, reader: Reader, book: Book) -> int:
        loan = reader.remove_loan(book.isbn)
        book.mark_as_available()
        return self.penalties.calculate_penalty(loan["due_date"], date.today())


if __name__ == "__main__":
    library = Library()
    reader = Reader("reader-1")
    book = Book("978-5-389-06256-6", "Мастер и Маргарита")

    print("Вернуть до", library.borrow_book(reader, book))
    print("Штраф при возврате сегодня", library.return_book(reader, book), "₽")