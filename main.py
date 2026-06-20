"""
Library Management System
Program untuk mengelola data buku perpustakaan dengan fitur add, view, search, 
borrow, return, delete, dan edit buku. Data disimpan ke file books.txt.
"""

# ===== VARIABLE & IMPORT =====
books = []
file_name = "books.txt"


# ===== CLASS DEFINITIONS =====

class Book:
    """Class utama untuk buku"""
    
    def __init__(self, title, author, year, status="Available"):
        self.title = title
        self.author = author
        self.year = year
        self.status = status
    
    def get_info(self):
        """Menampilkan info buku"""
        return f"{self.title} by {self.author} ({self.year}) - {self.status}"
    
    def show_category(self):
        """Menampilkan kategori buku"""
        return "General"
    
    def change_status(self, new_status):
        """Mengubah status buku"""
        self.status = new_status
    
    def to_string(self):
        """Format untuk simpan ke file"""
        return f"{self.title}|{self.author}|{self.year}|{self.status}"


class NovelBook(Book):
    """Class untuk buku Novel (Inheritance dari Book)"""
    
    def __init__(self, title, author, year, status="Available"):
        super().__init__(title, author, year, status)
    
    def show_category(self):
        """Polymorphism: menampilkan kategori Novel"""
        return "Novel"
    
    def get_info(self):
        """Polymorphism: format info berbeda untuk Novel"""
        return f"[Novel] {self.title} - {self.author} - {self.year} - {self.status}"
    
    def to_string(self):
        return f"Novel|{self.title}|{self.author}|{self.year}|{self.status}"


class EducationBook(Book):
    """Class untuk buku Education (Inheritance dari Book)"""
    
    def __init__(self, title, author, year, status="Available"):
        super().__init__(title, author, year, status)
    
    def show_category(self):
        """Polymorphism: menampilkan kategori Education"""
        return "Education"
    
    def get_info(self):
        """Polymorphism: format info berbeda untuk Education"""
        return f"[Education] {self.title} - {self.author} - {self.year} - {self.status}"
    
    def to_string(self):
        return f"Education|{self.title}|{self.author}|{self.year}|{self.status}"


# ===== FUNCTION DEFINITIONS =====

def load_from_file():
    """Function: membaca data buku dari file (Read file)"""
    global books
    try:
        with open(file_name, 'r') as file:
            for line in file:  # Perulangan: for loop
                if line.strip():
                    parts = line.strip().split('|')
                    if len(parts) == 5:
                        book_type = parts[0]
                        title = parts[1]
                        author = parts[2]
                        year = parts[3]
                        status = parts[4]
                        
                        # Logic if: membedakan jenis buku
                        if book_type == "Novel":
                            book = NovelBook(title, author, year, status)
                        elif book_type == "Education":
                            book = EducationBook(title, author, year, status)
                        else:
                            continue
                        
                        books.append(book)
        
        print("Data buku berhasil dimuat dari file.\n")
    
    except FileNotFoundError:
        print("File books.txt tidak ditemukan. File akan dibuat saat save.\n")
    except Exception as e:
        print(f"Error membaca file: {e}\n")


def save_to_file():
    """Function: menyimpan data buku ke file (Write file)"""
    try:
        with open(file_name, 'w') as file:
            for book in books:  # Perulangan: for loop
                file.write(book.to_string() + '\n')
        print("Data berhasil disimpan ke file books.txt\n")
    except Exception as e:
        print(f"Error menyimpan file: {e}\n")


def add_book():
    """Function: menambah buku baru"""
    print("\n========== ADD BOOK ==========")
    
    # Validasi jenis buku dengan perulangan
    while True:
        book_type = input("Jenis Buku (Novel/Education): ").strip().capitalize()
        if book_type in ["Novel", "Education"]:  # Logic if
            break
        print("Error: Hanya Novel atau Education!")
    
    # Validasi judul dengan perulangan
    while True:
        title = input("Judul Buku: ").strip()
        if title:  # Logic if
            break
        print("Error: Judul tidak boleh kosong!")
    
    # Validasi pengarang dengan perulangan
    while True:
        author = input("Pengarang: ").strip()
        if author:  # Logic if
            break
        print("Error: Pengarang tidak boleh kosong!")
    
    # Validasi tahun dengan perulangan
    while True:
        try:
            year = int(input("Tahun Terbit: ").strip())
            if year > 0:  # Logic if
                break
            print("Error: Tahun harus angka positif!")
        except ValueError:
            print("Error: Tahun harus berupa angka!")
    
    # Membuat object dengan polymorphism
    if book_type == "Novel":
        new_book = NovelBook(title, author, year)
    else:
        new_book = EducationBook(title, author, year)
    
    books.append(new_book)  # Variable: tambah ke list
    print(f"Buku '{title}' berhasil ditambahkan.\n")
    save_to_file()


def show_books():
    """Function: menampilkan semua buku"""
    print("\n========== SHOW ALL BOOKS ==========")
    
    if not books:  # Logic if
        print("No books available.\n")
        return
    
    # Perulangan: for loop untuk tampilkan semua buku
    for i, book in enumerate(books, 1):
        print(f"{i}. {book.get_info()}")
    print()


def search_book():
    """Function: mencari buku berdasarkan judul"""
    print("\n========== SEARCH BOOK ==========")
    
    search_title = input("Cari judul buku: ").strip().lower()
    
    found = False
    # Perulangan: for loop untuk cari buku
    for book in books:
        if book.title.lower() == search_title:  # Logic if
            print("Book found:")
            print(book.get_info())
            found = True
            break
    
    if not found:  # Logic if
        print("Book not found.")
    print()


def borrow_book():
    """Function: meminjam buku"""
    print("\n========== BORROW BOOK ==========")
    
    borrow_title = input("Judul buku yang ingin dipinjam: ").strip().lower()
    
    found = False
    # Perulangan: for loop untuk cari dan update buku
    for book in books:
        if book.title.lower() == borrow_title:  # Logic if
            found = True
            if book.status == "Available":  # Logic if
                book.change_status("Borrowed")
                print(f"Buku '{book.title}' berhasil dipinjam.\n")
                save_to_file()
            else:
                print(f"Buku '{book.title}' sedang dipinjam.\n")
            break
    
    if not found:  # Logic if
        print("Buku tidak ditemukan.\n")


def return_book():
    """Function: mengembalikan buku"""
    print("\n========== RETURN BOOK ==========")
    
    return_title = input("Judul buku yang ingin dikembalikan: ").strip().lower()
    
    found = False
    # Perulangan: for loop untuk cari dan update buku
    for book in books:
        if book.title.lower() == return_title:  # Logic if
            found = True
            if book.status == "Borrowed":  # Logic if
                book.change_status("Available")
                print(f"Buku '{book.title}' berhasil dikembalikan.\n")
                save_to_file()
            else:
                print(f"Buku '{book.title}' belum dipinjam.\n")
            break
    
    if not found:  # Logic if
        print("Buku tidak ditemukan.\n")


def delete_book():
    """Function: menghapus buku (Bonus)"""
    print("\n========== DELETE BOOK ==========")
    
    delete_title = input("Judul buku yang ingin dihapus: ").strip().lower()
    
    found = False
    # Perulangan: for loop dengan enumerate untuk dapat index
    for i, book in enumerate(books):
        if book.title.lower() == delete_title:  # Logic if
            deleted = books.pop(i)
            print(f"Buku '{deleted.title}' berhasil dihapus.\n")
            save_to_file()
            found = True
            break
    
    if not found:  # Logic if
        print("Buku tidak ditemukan.\n")


def edit_book():
    """Function: mengedit buku (Bonus)"""
    print("\n========== EDIT BOOK ==========")
    
    edit_title = input("Judul buku yang ingin diedit: ").strip().lower()
    
    found = False
    # Perulangan: for loop untuk cari buku
    for book in books:
        if book.title.lower() == edit_title:  # Logic if
            found = True
            print(f"Data saat ini: {book.get_info()}\n")
            
            new_title = input("Judul baru (Enter jika tidak diubah): ").strip()
            if new_title:  # Logic if
                book.title = new_title
            
            new_author = input("Pengarang baru (Enter jika tidak diubah): ").strip()
            if new_author:  # Logic if
                book.author = new_author
            
            new_year = input("Tahun baru (Enter jika tidak diubah): ").strip()
            if new_year:  # Logic if
                try:
                    book.year = int(new_year)
                except ValueError:
                    print("Tahun tidak valid, tetap menggunakan yang lama.")
            
            print("Data buku berhasil diupdate.\n")
            save_to_file()
            break
    
    if not found:  # Logic if
        print("Buku tidak ditemukan.\n")


def show_statistics():
    """Function: menampilkan statistik buku (Bonus)"""
    print("\n========== STATISTICS ==========")
    
    total = len(books)
    available = sum(1 for book in books if book.status == "Available")  # Perulangan
    borrowed = sum(1 for book in books if book.status == "Borrowed")  # Perulangan
    
    print(f"Total Buku: {total}")
    print(f"Tersedia: {available}")
    print(f"Dipinjam: {borrowed}\n")


def display_menu():
    """Function: menampilkan menu"""
    print("\n" + "="*40)
    print("  LIBRARY MANAGEMENT SYSTEM")
    print("="*40)
    print("1. Add Book")
    print("2. Show All Books")
    print("3. Search Book")
    print("4. Borrow Book")
    print("5. Return Book")
    print("6. Delete Book")
    print("7. Edit Book")
    print("8. Show Statistics")
    print("9. Save Data")
    print("10. Exit")
    print("="*40)


def main():
    """Function: program utama"""
    print("\nWelcome to Library Management System!")
    load_from_file()
    
    # Perulangan: while loop untuk menu utama
    while True:
        display_menu()
        
        choice = input("Pilih menu (1-10): ").strip()
        
        # Logic if: validasi dan eksekusi menu
        if choice == "1":
            add_book()
        elif choice == "2":
            show_books()
        elif choice == "3":
            search_book()
        elif choice == "4":
            borrow_book()
        elif choice == "5":
            return_book()
        elif choice == "6":
            delete_book()
        elif choice == "7":
            edit_book()
        elif choice == "8":
            show_statistics()
        elif choice == "9":
            save_to_file()
        elif choice == "10":
            print("\nTerima kasih! Program berakhir.\n")
            save_to_file()
            break
        else:
            print("Error: Pilihan hanya 1-10!\n")


# ===== PROGRAM ENTRY POINT =====
if __name__ == "__main__":
    main()
