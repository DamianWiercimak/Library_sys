from library.Librarian import Librarian
from library.Library import Library
from library.Reader import Reader



def menu_librarian(lib, admin):
    while True:
        print("----LIBRARY SYSTEM----")
        print("------LIBRARIAN------")
        print()
        print("1. Add book")
        print("2. Delete book")
        print("3. Delete reader")
        print("4. Return book")
        print("5. Show library")
        print("6. Exit")
        print()

        x = int(input())
        if x in range(1, 7):
            match x:
                case 1:
                    title = input("Enter book title to add: ")
                    admin.add_book(lib, title)
                    print(f"Added {title} to library")
                case 2:
                    admin.del_book(lib)
                case 3:
                    admin.del_reader(lib)
                case 4:
                    title = input("Enter book title to return: ")
                    admin.return_book(lib, title)
                case 5:
                    admin.show_library(lib)
                case 6:
                    print("exit")
                    break
                case _:
                    print("You provided an unacceptable value")



def menu_reader(lib, reader):
    while True:
        print("----LIBRARY SYSTEM----")
        print("--------READER--------")
        print()
        print("1. Rent book")
        print("2. Reserve book")
        print("3. Prelong book")
        print("4. Show library")
        print("5. Show My library")
        print("6. Show available books")
        print("7. Exit")
        print()
        i = 0
        x = int(input())
        if x in range(1, 8):

            match x:
                case 1:
                    available = reader.rent_available(lib)
                    print("Books available to rent: ")
                    for b in available:
                        i += 1
                        print(f"{i}. {b.title}")

                    choice = int(input("Give book number to rent: "))
                    reader.rent(lib,available[choice-1].title)
                    print(f"{available[choice-1].title} is in your library")
                case 2:
                    available = reader.reserve_available(lib)
                    print("Books available to reserve: ")
                    for b in available:
                        i += 1
                        print(f"{i}. {b.title}")
                    choice = int(input("Give book number to reserve: "))
                    reader.reserve(lib, available[choice-1].title)
                case 3:
                    print("Books available to prelong: ")
                    for b in reader.account:
                        i += 1
                        print(f"{i}. {b.title}")

                    choice = int(input("Give book number to prelong"))
                    reader.prelong(lib, reader.account[choice-1].title)
                    print(f"{reader.account[choice-1].title} is prelonged")
                case 4:
                    reader.show_library(lib)
                case 5:
                    reader.show_my_library(lib)
                case 6:
                    reader.show_available_library(lib)
                case 7:
                    print("exit")
                    break
                case _:
                    print("You provided an unacceptable value")



def check_login_password(lib, log, pas):
    for i in lib.readers:
        if log == i.login and pas == i.password:
            return i
    return None



def sign_in(lib, admin):
    login = input("Login: ")
    password = input("Password: ")
    if login and password:
        if login == admin.login and password == admin.password:
            menu_librarian(lib,admin)
        else:
            reader = check_login_password(lib,login, password)
            if reader:
                menu_reader(lib,reader)
            else:
                print("login or password incorrect")
    else:
        print("login or password not provided")



def sign_up(lib,admin):
    login = input("Enter Your login: ")
    password = input("Enter Your password: ")
    password_check = input("Repeat Your password: ")

    if login and password and password_check:
        users = [i.login for i in lib.readers]
        if login in users:
            print("User with this login already exists")
        elif password == password_check:
             admin.add_reader(lib,login,password)
        else:
            print("the passwords differ")
    else:
        print("login or password not provided")


def start_app():
    lib = Library()
    lib.read()
    admin = Librarian(1, "Admin", "admin")

    while True:
        print("----LIBRARY SYSTEM----")
        print()
        print("1. Sign in")
        print("2. Sign up")
        print("3. Exit")
        print()

        x = int(input())
        if x in range(1, 4):
            match x:
                case 1:
                    sign_in(lib,admin)
                case 2:
                    sign_up(lib,admin)
                case 3:
                    print("exit")
                    return
                case _:
                    print("You provided an unacceptable value")
            lib.save()
