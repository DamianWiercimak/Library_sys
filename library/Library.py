import json
from library.Book import Book
from library.Reader import Reader
from library.Librarian import Librarian


class Library:
    def __init__(self):
        self.books = []
        self.readers = []

    def save(self):
        data = {
            "books": [
                {
                    "id" :book.id,
                    "title" :book.title,
                    "deadline" :book.deadline,
                    "is_available": book.is_available,
                    "who_read": book.who_read,
                    "reserved_by": book.reserved_by
                }
            for book in self.books
            ]
        }

        with open("library.json", "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii = False)

        data2 = {
            "readers": [
                {
                    "id": reader.id,
                    "login": reader.login,
                    "password": reader.password
                }
                 for reader in self.readers
            ]
        }

        with open("library_readers.json", "w", encoding="utf-8") as file:
                json.dump(data2, file, indent=4, ensure_ascii=False)



    def read(self):
        self.books = []
        with open("library.json", "r", encoding="utf-8") as file:
            data = json.load(file)
            for book in data["books"]:
                new_book = Book(book["id"], book["title"], book["deadline"], book["is_available"], book["who_read"], book["reserved_by"])
                self.books.append(new_book)

        self.readers = []
        with open("library_readers.json", "r", encoding="utf-8") as file:
            data2 = json.load(file)
            for reader in data2["readers"]:
                new_reader = Reader(reader["id"], reader["login"], reader["password"])
                self.readers.append(new_reader)

        for book in self.books:
            if book.who_read is not None:
                for reader in self.readers:
                    if reader.id == book.who_read:
                        reader.account.append(book)
                        break