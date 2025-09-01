"""
Library Management System

Task:
- Create functions to manage a library using dictionaries and lists.
- Each book is stored in a dictionary with fields: { "id": int, "title": str, "author": str, "available": bool }
- Users can borrow and return books.
- Support *args for searching books by multiple fields (title, author).
- Support **kwargs for adding optional book details like "year", "genre".


// NOT FOR THIS ASSIGNMENT
Future OOP Extension:
- Books as a Book class.
- Library as a Library class with borrow() and return() methods.
"""

library = []

def add_book(**book):
    """Add a new book into the library with flexible details."""
    required_fields = ["id", "title", "author"]
    if all(field in book for field in required_fields):
        book["available"] = True
        library.append(book)
        return f"Book {book['title']} added successfully!"
    else:
        return "Missing required fields (id, title, author)."

def search_books(*search_param):
    """Search for books by multiple keywords (title, author)."""
    results = []
    for book in library:
        for param in search_param:
            if param.lower() in book.get("title", "").lower() or param.lower() in book.get("author", "").lower():
                results.append(book)
                break
    return results

def borrow_book(book_id):
    """Borrow a book if available."""
    for book in library:
        if book["id"] == book_id:
            if book["available"]:
                book["available"] = False
                return f"You borrowed {book['title']}."
            else:
                return f"Book {book['title']} is not available."
    return "Book not found."

def return_book(book_id):
    """Return a borrowed book."""
    for book in library:
        if book["id"] == book_id:
            if not book["available"]:
                book["available"] = True
                return f"You returned {book['title']}."
            else:
                return f"Book {book['title']} is already available."
    return "Book not found."

print(add_book(id=1, title="Book 1", author="Author 1", year=2020, genre="Fiction"))
print(add_book(id=2, title="Book 2", author="Author 2"))
print(search_books("Book", "Author"))
print(borrow_book(1))
print(return_book(1))