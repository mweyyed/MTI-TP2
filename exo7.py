from abc import ABC, abstractmethod

class Person(ABC):
    def __init__(self, name):
        self._name = name


class Book:
    def __init__(self, title):
        self.title = title
        self.is_borrowed = False


class Member(Person):
    def borrow(self, book):
        if book.is_borrowed:
            raise Exception("Book already borrowed!")
        book.is_borrowed = True
        print(f"{self._name} borrowed '{book.title}'.")

    def return_book(self, book):
        book.is_borrowed = False
        print(f"{self._name} returned '{book.title}'.")


class Librarian(Person):
    def add_book(self, library, book):
        library.books.append(book)

    def remove_book(self, library, book):
        library.books.remove(book)


class Library:
    def __init__(self):
        self.books = []

    def available_books(self):
        return [b.title for b in self.books if not b.is_borrowed]
