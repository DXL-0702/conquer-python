from dataclasses import dataclass


class BookUnavailableError(Exception):
    pass


@dataclass
class Book:
    isbn: str
    title: str
    copies: int = 1

    def borrow(self) -> None:
        if self.copies <= 0:
            raise BookUnavailableError(f"{self.title} is unavailable")
        self.copies -= 1

    def return_copy(self) -> None:
        self.copies += 1


@dataclass
class Member:
    member_id: str
    name: str
    borrowed: list[str]


class Library:
    def __init__(self) -> None:
        self.books: dict[str, Book] = {}
        self.members: dict[str, Member] = {}

    def add_book(self, book: Book) -> None:
        if book.isbn in self.books:
            self.books[book.isbn].copies += book.copies
        else:
            self.books[book.isbn] = book

    def register_member(self, member: Member) -> None:
        self.members[member.member_id] = member

    def borrow_book(self, member_id: str, isbn: str) -> None:
        book = self.books[isbn]
        member = self.members[member_id]
        book.borrow()
        member.borrowed.append(isbn)

    def return_book(self, member_id: str, isbn: str) -> None:
        member = self.members[member_id]
        if isbn not in member.borrowed:
            raise ValueError("member did not borrow this book")
        member.borrowed.remove(isbn)
        self.books[isbn].return_copy()


if __name__ == "__main__":
    library = Library()
    library.add_book(Book("978-0", "Python OOP", 2))
    library.register_member(Member("m1", "Alice", []))
    library.borrow_book("m1", "978-0")
    print(library.members["m1"])
    library.return_book("m1", "978-0")
    print(library.books["978-0"].copies)
