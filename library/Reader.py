
from library.User import User
from datetime import date, timedelta
class Reader(User):
    def __init__(self, id, login, password):
        super().__init__(id, login, password)
        self.account = []

    def rent_available(self, lib):
        return [b for b in lib.books if b.is_available and (b.reserved_by is None or b.reserved_by == self.id)]

    def reserve_available(self, lib):
        return [b for b in lib.books if not b.is_available and b.reserved_by is None and b.who_read != self.id]

    def rent(self, lib, book_name):
        for b in lib.books:
            if b.title == book_name and b.is_available and (b.reserved_by is None or b.reserved_by == self.id):
                self.account.append(b)
                b.is_available = False
                b.deadline = str(date.today()+timedelta(days = 30))
                b.who_read = self.id
                b. reserved_by = None
                return
        print("This book cannot be rented")

    def reserve(self,lib, book_name):
       for b in lib.books:
           if b.title == book_name:
               if b.is_available:
                   print("This book is available, You can rent it")
                   return
               elif b.who_read == self.id:
                   print("This book is already in you library")
                   return
               elif b.reserved_by is not None:
                   print("This book is reserved by other reader")
                   return
               else:
                   b.reserved_by = self.id
                   print("This book is reserved for You")
                   return
       print("Book not found")

    def prelong(self, lib, book_name):
        for b in self.account:
            if b.title == book_name:
                curr_date = date.fromisoformat(b.deadline)
                b.deadline = str(curr_date + timedelta(days = 30))
                return
        raise ValueError("You don't have this book in your library")

    def show_library(self,lib):
        for b in lib.books:
            print(f"title: {b.title}, deadline: {b.deadline}, is_available: {b.is_available}")

    def show_available_library(sefl,lib):
        for b in lib.books:
            if b.is_available:
                print(f"title: {b.title}")

    def show_my_library(self,lib):
        for b in self.account:
            print(f"title: {b.title}, deadline: {b.deadline}")

    def __repr__(self):
        return f"id: {self.id}, login: {self.login}, password: {self.password}"