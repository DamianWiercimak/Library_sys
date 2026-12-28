from urllib.response import addinfo

import customtkinter
from psutil import users
from wcwidth import width

from library.Library import Library
from library.Librarian import Librarian
from library.cli import sign_up

customtkinter.set_appearance_mode("system")
customtkinter.set_default_color_theme("blue")

class App(customtkinter.CTk):
    def __init__(self):
        super().__init__()
        self.title("LIBRARY")
        self.geometry("960x540")
        self.grid_columnconfigure(0, weight=1)
        self.lib = Library()
        self.lib.read()
        self.admin = Librarian(1, "Admin", "admin")
        self.show_main_menu()


    def clear_window(self):
        for w in self.winfo_children():
            w.destroy()

    def show_main_menu(self):
        self.clear_window()

        title = customtkinter.CTkLabel(self, text="LIBRARY", font=("Arial", 18, "bold"))
        title.grid(row=0, column=0, pady=5)

        signin_btn = customtkinter.CTkButton(self, text="Log in",command=self.show_signin)
        signin_btn.grid(row=1,column=0,padx=20, pady=5)

        signup_btn = customtkinter.CTkButton(self, text="Sing up",command=self.show_signup)
        signup_btn.grid(row=2,column=0,padx=20, pady=5)

        exit_btn = customtkinter.CTkButton(self, text="Exit",command=self.destroy)
        exit_btn.grid(row=3,column=0,padx=20, pady=5)

    def show_signin(self):
        self.clear_window()

        title = customtkinter.CTkLabel(self, text="SIGN IN", font=("Arial",18,"bold"))
        title.grid(row=0,column=0,pady=5)

        self.login_entry = customtkinter.CTkEntry(self, placeholder_text="Login")
        self.login_entry.grid(row=1,column=0,pady=5)

        self.pass_entry = customtkinter.CTkEntry(self, placeholder_text="Password",show="*")
        self.pass_entry.grid(row=2, column=0, pady=5)

        login_btn = customtkinter.CTkButton(self, text="Log in",command=self.login)
        login_btn.grid(row=3, column=0, pady=5)

        back_btn = customtkinter.CTkButton(self, text="Back", command=self.show_main_menu)
        back_btn.grid(row=4,column=0,pady=5)

        self.error_label = customtkinter.CTkLabel(self,text="",text_color="red")
        self.error_label.grid(row=5,column=0,pady=5)

    def show_signup(self):
        self.clear_window()

        title = customtkinter.CTkLabel(self, text="SIGN UP", font=("Arial", 18, "bold"))
        title.grid(row=0, column=0, pady=5)

        self.login_entry = customtkinter.CTkEntry(self, placeholder_text="Login")
        self.login_entry.grid(row=1, column=0, pady=5)

        self.pass_entry = customtkinter.CTkEntry(self, placeholder_text="Password", show="*")
        self.pass_entry.grid(row=2, column=0, pady=5)

        self.pass_entry_2 = customtkinter.CTkEntry(self, placeholder_text="Repeat password", show="*")
        self.pass_entry_2.grid(row=3, column=0, pady=5)

        signup_btn = customtkinter.CTkButton(self, text="Sign up",command=self.sign_up)
        signup_btn.grid(row=4, column=0, pady=5)

        back_btn = customtkinter.CTkButton(self, text="Back", command=self.show_main_menu)
        back_btn.grid(row=5, column=0, pady=5)

        self.error_label = customtkinter.CTkLabel(self, text="", text_color="red")
        self.error_label.grid(row=5, column=0, pady=5)

    def show_librarian_menu(self):
        self.clear_window()
        self.grid_columnconfigure(1, weight=0)
        title = customtkinter.CTkLabel(self, text="LIBRARIAN MENU", font=("Arial", 18, "bold"))
        title.grid(row=0, column=0, pady=5)

        return_btn = customtkinter.CTkButton(self, text="Return book",command=self.show_return_book)
        return_btn.grid(row=1, column=0, pady=5)

        add_btn = customtkinter.CTkButton(self, text="Add book",command=self.show_add_book)
        add_btn.grid(row=2, column=0, pady=5)

        del_btn = customtkinter.CTkButton(self, text="Delete book", command=self.show_del_book)
        del_btn.grid(row=3, column=0, pady=5)

        del_r_btn = customtkinter.CTkButton(self, text="Delete reader", command=self.show_delete_reader)
        del_r_btn.grid(row=4, column=0, pady=5)

        show_btn = customtkinter.CTkButton(self, text="Show library", command=self.show_library)
        show_btn.grid(row=5, column=0, pady=5)

        exit_btn = customtkinter.CTkButton(self, text="Exit", command=self.show_main_menu)
        exit_btn.grid(row=6, column=0, pady=5)

    def show_reader_menu(self):
        self.clear_window()
        self.grid_columnconfigure(1, weight=0)
        title = customtkinter.CTkLabel(self, text="READER", font=("Arial", 18, "bold"))
        title.grid(row=0, column=0, pady=5)

        rent_btn = customtkinter.CTkButton(self, text="Rent book", command=self.show_rent_book)
        rent_btn.grid(row=1, column=0, pady=5)

        reserve_btn = customtkinter.CTkButton(self, text="Reserve book", command=self.show_reserve_book)
        reserve_btn.grid(row=2, column=0, pady=5)

        prelong_btn = customtkinter.CTkButton(self, text="Prelong book", command=self.show_prelong_book)
        prelong_btn.grid(row=3, column=0, pady=5)

        show_lib_btn = customtkinter.CTkButton(self, text="Show My library", command=self.show_my_library)
        show_lib_btn.grid(row=4, column=0, pady=5)

        exit_btn = customtkinter.CTkButton(self, text="Exit", command=self.show_main_menu)
        exit_btn.grid(row=5, column=0, pady=5)

    def login(self):
        login = self.login_entry.get().strip()
        password = self.pass_entry.get().strip()

        if not login or not password:
            self.error_label.configure(text="Login or password not provided")
            return

        if login == self.admin.login and password == self.admin.password:
            self.show_librarian_menu()
        else:
            for r in self.lib.readers:
                if r.login == login and r.password == password:
                    self.current_reader = r
                    self.show_reader_menu()
                    return
            self.error_label.configure(text="Login or password incorrect")

    def sign_up(self):
        login = self.login_entry.get().strip()
        password = self.pass_entry.get().strip()
        password2 = self.pass_entry_2.get().strip()

        if login and password and password2:
            user = [i.login for i in self.lib.readers]
            if login in user:
                self.error_label.configure(text="User with this login already exist")
            elif password == password2:
                self.admin.add_reader(self.lib,login,password)
                self.lib.save()
                self.show_main_menu()
            else:
                self.error_label.configure(text="The passwords differ")
        else:
            self.error_label.configure(text="Login or Password not provided")

    def show_add_book(self):
        self.clear_window()

        title = customtkinter.CTkLabel(self, text="ADD BOOK", font=("Arial", 18, "bold"))
        title.grid(row=0, column=0, pady=5)

        self.title_entry = customtkinter.CTkEntry(self, placeholder_text="Title")
        self.title_entry.grid(row=1, column=0, pady=5)

        add_btn = customtkinter.CTkButton(self, text="Add", command=self.handle_add_book)
        add_btn.grid(row=2, column=0, pady=5)


        back_btn = customtkinter.CTkButton(self, text="Back", command=self.show_librarian_menu)
        back_btn.grid(row=3, column=0, pady=5)

    def handle_add_book(self):
        title = self.title_entry.get().strip()
        self.admin.add_book(self.lib, title)
        self.lib.save()

    def show_del_book(self):
        self.clear_window()
        title = customtkinter.CTkLabel(self, text="DELETE BOOK", font=("Arial", 18,"bold"))
        title.grid(row=0,column=0,pady=5)

        self.search_entry = customtkinter.CTkEntry(self, placeholder_text="Search book by title...", width=300)
        self.search_entry.grid(row=1, column=0, pady=5)

        self.search_entry.bind("<KeyRelease>", self.filter_delete_books)

        self.delete_book_frame = customtkinter.CTkScrollableFrame(self, width=500, height=300)
        self.delete_book_frame.grid(row=2, column=0, pady=5, padx=5)
        self.delete_book_frame.grid_columnconfigure(0, weight=1)

        back_btn = customtkinter.CTkButton(self, text="Back", command=self.show_librarian_menu)
        back_btn.grid(row=3, column=0, pady=5)

        self.filter_delete_books()

    def filter_delete_books(self, event = None):
        query = self.search_entry.get().strip().lower()

        for w in self.delete_book_frame.winfo_children():
            w.destroy()

        filtered = [b for b in self.lib.books if query in b.title.lower()]
        if filtered:
            for idx, book in enumerate(filtered):
                lbl = customtkinter.CTkLabel(self.delete_book_frame, text=book.title, anchor="w")
                lbl.grid(row=idx, column=0, padx=5, pady=5, sticky="w")

                btn = customtkinter.CTkButton(self.delete_book_frame, text="Delete", width=80,
                                              command=lambda b=book: self.handle_del_book(b))
                btn.grid(row=idx, column=1, padx=5, pady=5)
        else:
            empty_lbl = customtkinter.CTkLabel(self.delete_book_frame, text="No matching books")
            empty_lbl.grid(row=0, column=0, pady=5)

    def handle_del_book(self, book):
        self.admin.del_book(self.lib, book.title)
        self.lib.save()
        self.filter_delete_books()

    def show_return_book(self):
        self.clear_window()
        title = customtkinter.CTkLabel(self, text="RETURN BOOK", font=("Arial", 18, "bold"))
        title.grid(row=0, column=0, pady=5)

        self.search_entry = customtkinter.CTkEntry(self, placeholder_text="Search book by title...", width=300)
        self.search_entry.grid(row=1, column=0, pady=5)

        self.search_entry.bind("<KeyRelease>", self.filter_return_books)

        self.return_frame = customtkinter.CTkScrollableFrame(self, width=500, height=300)
        self.return_frame.grid(row=2, column=0, pady=5, padx=5)
        self.return_frame.grid_columnconfigure(0, weight=1)

        back_btn = customtkinter.CTkButton(self, text="Back", command=self.show_librarian_menu)
        back_btn.grid(row=3, column=0, pady=5)

        self.filter_return_books()

    def filter_return_books(self, event = None):
        query = self.search_entry.get().strip().lower()

        for w in self.return_frame.winfo_children():
            w.destroy()

        filtered = [b for b in self.lib.books if (query in b.title.lower() and not b.is_available)]
        if filtered:
            for idx, book in enumerate(filtered):
                overdue = book.delay()
                if overdue > 0:
                    fine = book.calculate_fine()
                    text = f"{book.title} (OVERDUE {overdue}d - Fine: {fine:.2f} PLN)"
                    color = "red"
                else:
                    text = f"{book.title} (Due: {book.deadline})"
                    color = ("black", "white")

                lbl = customtkinter.CTkLabel(self.return_frame, text=text, text_color=color, anchor="w")
                lbl.grid(row=idx, column=0, padx=5, pady=5, sticky="w")

                btn = customtkinter.CTkButton(self.return_frame, text="Return", width=80,
                                              command=lambda b=book: self.handle_return_book(b))
                btn.grid(row=idx, column=1, padx=5, pady=5)
        else:
            empty_lbl = customtkinter.CTkLabel(self.return_frame, text="No matching books")
            empty_lbl.grid(row=0, column=0, pady=5)


    def handle_return_book(self, book):
        self.admin.return_book(self.lib,book.title)
        self.lib.save()
        self.filter_return_books()

    def show_delete_reader(self):
        self.clear_window()
        title = customtkinter.CTkLabel(self, text="DELETE READER", font=("Arial", 18, "bold"))
        title.grid(row=0, column=0, pady=5)

        self.search_entry = customtkinter.CTkEntry(self, placeholder_text="Search reader by login...", width=300)
        self.search_entry.grid(row=1, column=0, pady=5)

        self.search_entry.bind("<KeyRelease>", self.filter_delete_readers)

        self.delete_reader_frame = customtkinter.CTkScrollableFrame(self, width=500, height=300)
        self.delete_reader_frame.grid(row=2, column=0, pady=5, padx=5)
        self.delete_reader_frame.grid_columnconfigure(0, weight=1)

        back_btn = customtkinter.CTkButton(self, text="Back", command=self.show_librarian_menu)
        back_btn.grid(row=3, column=0, pady=5)

        self.filter_delete_readers()

        back_btn = customtkinter.CTkButton(self, text="Back", command=self.show_librarian_menu)
        back_btn.grid(row=3, column=0, pady=5)

    def filter_delete_readers(self, event = None):
        query = self.search_entry.get().strip().lower()

        for w in self.delete_reader_frame.winfo_children():
            w.destroy()

        filtered = [r for r in self.lib.readers if query in r.login.lower()]
        if filtered:
            for idx, reader in enumerate(filtered):
                lbl = customtkinter.CTkLabel(self.delete_reader_frame, text=reader.login, anchor="w")
                lbl.grid(row=idx, column=0, padx=5, pady=5, sticky="w")

                btn = customtkinter.CTkButton(self.delete_reader_frame, text="Delete", width=80,
                                              command=lambda r=reader: self.handle_delete_reader(r))
                btn.grid(row=idx, column=1, padx=5, pady=5)
        else:
            empty_lbl = customtkinter.CTkLabel(self.delete_reader_frame, text="No matching books")
            empty_lbl.grid(row=0, column=0, pady=5)

    def handle_delete_reader(self, reader):
        self.admin.del_reader(self.lib,reader.login)
        self.lib.save()
        self.filter_delete_readers()

    def show_library(self):
        self.clear_window()

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)

        title = customtkinter.CTkLabel(self, text="LIBRARY OVERVIEW", font=("Arial", 18, "bold"))
        title.grid(row=0, column=0, columnspan=10,padx=5, pady=5)

        readers_frame = customtkinter.CTkScrollableFrame(self, label_text="READERS", width=400, height=300)
        readers_frame.grid(row=1, column=0, padx=5, pady=5)

        for idx, r in enumerate(self.lib.readers):
            text = f"ID: {r.id}, Login: {r.login}"
            label = customtkinter.CTkLabel(readers_frame, text=text, anchor="w")
            label.grid(row=idx, column=0, padx=5, pady=5, sticky="w")

        books_frame = customtkinter.CTkScrollableFrame(self, label_text="BOOKS", width=400, height=300)
        books_frame.grid(row=1, column=1, pady=5)

        for idx, b in enumerate(self.lib.books):
            status = "Available" if b.is_available else f"Rented by: {b.who_read}, due: {b.deadline}"
            text = f"ID: {b.id}, Title: {b.title}, {status}"
            label = customtkinter.CTkLabel(books_frame, text=text, anchor="w")
            label.grid(row=idx, column=0, padx=5, pady=5, sticky="w")

        back_btn = customtkinter.CTkButton(self, text="Back", command=self.show_librarian_menu)
        back_btn.grid(row=2, column=0, columnspan=2, pady=5)

    def show_my_library(self):
        self.clear_window()

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)

        title = customtkinter.CTkLabel(self, text="MY LIBRARY", font=("Arial", 18, "bold"))
        title.grid(row=0, column=0, columnspan=2, padx=5, pady=10)

        # Obliczamy łączną karę za wszystkie przetrzymane książki czytelnika
        total_fine = sum(b.calculate_fine() for b in self.current_reader.account)
        if total_fine > 0:
            fine_lbl = customtkinter.CTkLabel(
                self,
                text=f"Total fine to pay: {total_fine:.2f} PLN",
                text_color="red",
                font=("Arial", 14, "bold")
            )
            fine_lbl.grid(row=1, column=0, columnspan=2, pady=5)


        my_frame = customtkinter.CTkScrollableFrame(self, label_text="My books", width=420, height=300)
        my_frame.grid(row=2, column=0, padx=10, pady=5)

        if self.current_reader.account:
            for idx, b in enumerate(self.current_reader.account):
                overdue = b.delay()
                if overdue > 0:
                    fine = b.calculate_fine()
                    text = f"{b.title} | Due: {b.deadline} (OVERDUE {overdue}d - {fine:.2f} PLN)"
                    color = "red"
                else:
                    text = f"{b.title} | Due: {b.deadline}"
                    color = ("black", "white")

                lbl = customtkinter.CTkLabel(my_frame, text=text, text_color=color, anchor="w")
                lbl.grid(row=idx, column=0, pady=5, padx=5, sticky="w")
        else:
            lbl = customtkinter.CTkLabel(my_frame, text="No rented books")
            lbl.grid(row=0, column=0, pady=10, padx=5)


        my_reserved = customtkinter.CTkScrollableFrame(self, label_text="My reservation", width=420, height=300)
        my_reserved.grid(row=2, column=1, padx=10, pady=5)

        reservations = [b for b in self.lib.books if b.reserved_by == self.current_reader.id]

        if reservations:
            for idx, b in enumerate(reservations):
                text = f"Title: {b.title}"
                lbl = customtkinter.CTkLabel(my_reserved, text=text, anchor="w")
                lbl.grid(row=idx, column=0, pady=5, padx=5, sticky="w")
        else:
            lbl = customtkinter.CTkLabel(my_reserved, text="No reservations")
            lbl.grid(row=0, column=0, pady=10, padx=5)

        back_btn = customtkinter.CTkButton(self, text="Back", command=self.show_reader_menu)
        back_btn.grid(row=3, column=0, columnspan=2, pady=10)

    def show_rent_book(self):
        self.clear_window()
        title = customtkinter.CTkLabel(self, text="RENT BOOK", font=("Arial", 18, "bold"))
        title.grid(row=0, column=0, pady=5)

        self.search_entry = customtkinter.CTkEntry(self, placeholder_text="Search book by title...", width=300)
        self.search_entry.grid(row=1, column=0, pady=5)

        self.search_entry.bind("<KeyRelease>", self.filter_rent_books)

        self.rent_frame = customtkinter.CTkScrollableFrame(self, width=500, height=300)
        self.rent_frame.grid(row=2, column=0, padx=5, pady=5)
        self.rent_frame.grid_columnconfigure(0, weight=1)

        back_btn = customtkinter.CTkButton(self, text="Back", command=self.show_reader_menu)
        back_btn.grid(row=3, column=0, pady=5)

        self.filter_rent_books()

    def filter_rent_books(self, event = None):
        query = self.search_entry.get().strip().lower()

        for w in self.rent_frame.winfo_children():
            w.destroy()

        available = self.current_reader.rent_available(self.lib)
        filtered = [b for b in available if query in b.title.lower()]

        if filtered:
            for idx, book in enumerate(filtered):
                lbl = customtkinter.CTkLabel(self.rent_frame, text=book.title, anchor="w")
                lbl.grid(row=idx, column=0, padx=5, pady=5, sticky="w")

                btn = customtkinter.CTkButton(self.rent_frame, text="Rent", width=80,
                                              command=lambda b=book: self.handle_rent_book(b))
                btn.grid(row=idx, column=1, padx=5, pady=5)
        else:
            empty_lbl = customtkinter.CTkLabel(self.rent_frame, text="No matching books")
            empty_lbl.grid(row=0, column=0, pady=5)


    def handle_rent_book(self, book):
        self.current_reader.rent(self.lib, book.title)
        self.lib.save()
        self.filter_rent_books()


    def show_reserve_book(self):
        self.clear_window()
        title = customtkinter.CTkLabel(self, text="RESERVE BOOK", font=("Arial", 18, "bold"))
        title.grid(row=0, column=0, pady=5)

        self.search_entry = customtkinter.CTkEntry(self, placeholder_text="Search book by title...", width=300)
        self.search_entry.grid(row=1,column=0, pady=5)

        self.search_entry.bind("<KeyRelease>", self.filter_reserve_books)

        self.reserve_frame = customtkinter.CTkScrollableFrame(self, width=500, height=300)
        self.reserve_frame.grid(row=2, column=0, pady=5, padx=5)
        self.reserve_frame.grid_columnconfigure(0, weight=1)

        back_btn = customtkinter.CTkButton(self, text="Back", command=self.show_reader_menu)
        back_btn.grid(row=3, column=0, pady=5)

        self.filter_reserve_books()


    def filter_reserve_books(self, event = None):
        query = self.search_entry.get().strip().lower()

        for w in self.reserve_frame.winfo_children():
            w.destroy()

        available = self.current_reader.reserve_available(self.lib)
        filtered = [b for b in available if query in b.title.lower()]
        if filtered:
            for idx, book in enumerate(filtered):
                lbl = customtkinter.CTkLabel(self.reserve_frame, text=book.title, anchor="w")
                lbl.grid(row=idx, column=0, padx=5, pady=5, sticky="w")

                btn = customtkinter.CTkButton(self.reserve_frame, text="Reserve", width=80,
                                              command=lambda b=book: self.handle_reserve_book(b))
                btn.grid(row=idx, column=1, padx=5, pady=5)
        else:
            empty_lbl = customtkinter.CTkLabel(self.reserve_frame, text="No matching books")
            empty_lbl.grid(row=0, column=0, pady=5)

    def handle_reserve_book(self,book):

        self.current_reader.reserve(self.lib, book.title)
        self.lib.save()
        self.filter_reserve_books()

    def show_prelong_book(self):
        self.clear_window()
        title = customtkinter.CTkLabel(self, text="PRELONG BOOK", font=("Arial", 18, "bold"))
        title.grid(row=0, column=0, pady=5)

        self.search_entry = customtkinter.CTkEntry(self, placeholder_text="Search book by title...", width=300)
        self.search_entry.grid(row=1, column=0, pady=5)

        self.search_entry.bind("<KeyRelease>", self.filter_prelong_books)

        self.prelong_frame = customtkinter.CTkScrollableFrame(self, width=500, height=300)
        self.prelong_frame.grid(row=2, column=0, pady=5, padx=5)
        self.prelong_frame.grid_columnconfigure(0, weight=1)

        back_btn = customtkinter.CTkButton(self, text="Back", command=self.show_reader_menu)
        back_btn.grid(row=3, column=0, pady=5)

        self.filter_prelong_books()

    def filter_prelong_books(self, event = None):
        query = self.search_entry.get().strip().lower()

        for w in self.prelong_frame.winfo_children():
            w.destroy()

        filtered = [b for b in self.current_reader.account if query in b.title.lower()]
        if filtered:
            for idx, book in enumerate(filtered):
                lbl = customtkinter.CTkLabel(self.prelong_frame, text=book.title, anchor="w")
                lbl.grid(row=idx, column=0, padx=5, pady=5, sticky="w")

                btn = customtkinter.CTkButton(self.prelong_frame, text="Prelong", width=80,
                                              command=lambda b=book: self.handle_prelong_book(b))
                btn.grid(row=idx, column=1, padx=5, pady=5)
        else:
            empty_lbl = customtkinter.CTkLabel(self.prelong_frame, text="No matching books")
            empty_lbl.grid(row=0, column=0, pady=5)

    def handle_prelong_book(self, book):
        self.current_reader.prelong(self.lib, book.title)
        self.lib.save()
        self.filter_prelong_books()
app = App()
app.mainloop()

