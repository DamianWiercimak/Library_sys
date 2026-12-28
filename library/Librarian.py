from datetime import date, timedelta
from random import choice

from library.Reader import Reader
from library.User import User
from library.Book import Book

class Librarian(User):
    def __init__(self, id, login, password):
        super().__init__(id, login, password)

    def add_book(self, lib, title):
        titles = [i.title for i in lib.books]
        if title not in titles:
            id = max([b.id for b in lib.books],default=0)+1
            lib.books.append(Book(id, title, None, True, None))


    def del_book(self, lib, title):
        for b in lib.books:
            if b.title == title:
                lib.books.remove(b)
        return


    def add_reader(self, lib, name, pas):
            id = max([r.id for r in lib.readers],default=0)+1
            lib.readers.append(Reader(id, name, pas))

    def del_reader(self, lib, name):
        for r in lib.readers:
            if r.login == name:
                for b in list(r.account):
                    self.return_book(lib, b.title)
                print(f"{r.login} was removed")
                lib.readers.remove(r)
                return

    def show_library(self,lib):
        for r in lib.readers:
            print(f"id: {r.id}, login: {r.login}")
        print()
        for b in lib.books:
            print(f"id: {b.id}, title: {b.title}, deadline: {b.deadline}, is_available: {b.is_available}, who read: {b.who_read}")


    def return_book(self, lib, book_name):
        for b in lib.books:
            if b.title == book_name:
                if b.is_available:
                    print("This book is already in library")
                    return
                for r in lib.readers:
                    if r.id == b.who_read:
                        if b in r.account:
                            r.account.remove(b)
                        break
                if b.reserved_by is None:
                    b.is_available = True
                    b.who_read = None
                    b.reserved_by = None
                    b.deadline = None
                    print(f"Book: {b.title} returned to the shelf")
                else:
                    b.who_read = b.reserved_by
                    b.reserved_by = None
                    b.deadline = str(date.today() + timedelta(days=30))
                    b.is_available = False
                    for r in lib.readers:
                        if r.id == b.who_read:
                            r.account.append(b)
                            print(f"Book: {b.title} returned and lent to next reader (ID: {r.id}, login: {r.login})")
                            break
                return
        print("Book not found")