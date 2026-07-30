# Library Management System - Your Name - Python Essentials 1


# Returns (total_copies, copies_available) across the whole library as a tuple
def library_totals(books):
    total_copies = 0
    available_copies = 0
    for book in books.values():
        total_copies += book["total"]
        available_copies += book["available"]
    return total_copies, available_copies


# Returns (book_id, times_borrowed) for the most-borrowed book, or None if no books
def most_borrowed(books):
    if not books:
        return None
    best_id = None
    best_count = -1
    for book_id, book in books.items():
        if book["times_borrowed"] > best_count:
            best_count = book["times_borrowed"]
            best_id = book_id
    return best_id, best_count


# Asks for a number of copies, validates with try-except, returns int or None
def read_valid_copies():
    raw = input("Number of copies: ")
    try:
        copies = int(raw)
    except ValueError:
        print("That is not a valid number of copies.")
        return None
    if copies < 1:
        print("That is not a valid number of copies.")
        return None
    return copies


# Adds a new book OR adds copies to an existing title by the same author
def add_book(books):
    global next_book_number

    title = input("Title: ").strip()
    author = input("Author: ").strip()

    if not title or not author:
        print("Title and author cannot be blank.")
        return

    copies = read_valid_copies()
    if copies is None:
        return

    # Case-insensitive check: same title AND author already exists?
    for book_id, book in books.items():
        if book["title"].lower() == title.lower() and book["author"].lower() == author.lower():
            book["total"] += copies
            book["available"] += copies
            print(f"Added {copies} more copies of {book_id}: {book['title']} (now {book['total']} total)")
            return

    # No match found - create a brand new book entry
    book_id = "B" + str(next_book_number)
    books[book_id] = {
        "title": title,
        "author": author,
        "total": copies,
        "available": copies,
        "times_borrowed": 0,
    }
    next_book_number += 1
    print(f"Added {book_id}: {title} by {author} ({copies} copies)")


# Registers a new member with an empty borrowed list
def register_member(members):
    global next_member_number

    name = input("Name: ").strip()
    if not name:
        print("Name cannot be blank.")
        return

    member_id = "M" + str(next_member_number)
    members[member_id] = {"name": name, "borrowed": []}
    next_member_number += 1
    print(f"Registered {member_id}: {name}")


# One member borrows one book - enforces ALL rules, updates BOTH dictionaries
def borrow_book(books, members):
    member_id = input("Member ID: ").strip()
    book_id = input("Book ID: ").strip()

    if member_id not in members:
        print(f"{member_id} is not a registered member.")
        return
    if book_id not in books:
        print(f"{book_id} is not in the catalogue.")
        return

    member = members[member_id]
    book = books[book_id]

    if len(member["borrowed"]) >= 3:
        print(f"{member_id} already has the maximum of 3 books out.")
        return
    if book_id in member["borrowed"]:
        print(f"{member_id} already has {book_id} out.")
        return
    if book["available"] < 1:
        print(f"No copies of {book_id} are currently available.")
        return

    book["available"] -= 1
    book["times_borrowed"] += 1
    member["borrowed"].append(book_id)
    print(f"{member_id} borrowed {book_id}: {book['title']} "
          f"({book['available']} of {book['total']} copies now available)")


# One member returns one book - updates BOTH dictionaries
def return_book(books, members):
    member_id = input("Member ID: ").strip()
    book_id = input("Book ID: ").strip()

    if member_id not in members:
        print(f"{member_id} is not a registered member.")
        return

    member = members[member_id]

    if book_id not in member["borrowed"]:
        print(f"{member_id} does not have {book_id} out.")
        return

    member["borrowed"].remove(book_id)

    if book_id in books:
        books[book_id]["available"] += 1
        title = books[book_id]["title"]
    else:
        title = "an unknown book"

    print(f"{member_id} returned {book_id}: {title}")


# Case-insensitive keyword search over titles
def search_catalogue(books):
    if not books:
        print("The catalogue is empty.")
        return

    keyword = input("Search keyword: ").strip()
    matches = [(book_id, book) for book_id, book in books.items()
               if keyword.lower() in book["title"].lower()]

    if not matches:
        print("No books match that search.")
        return

    for book_id, book in matches:
        print(f"{book_id}: {book['title']} by {book['author']} - "
              f"{book['available']} of {book['total']} available")


# Prints one member with the TITLES of their borrowed books
def member_summary(books, members):
    member_id = input("Member ID: ").strip()

    if member_id not in members:
        print(f"{member_id} is not a registered member.")
        return

    member = members[member_id]
    print(f"{member_id} - {member['name']} | books out: {len(member['borrowed'])} of 3 allowed")

    if not member["borrowed"]:
        print("  (no books out)")
        return

    for book_id in member["borrowed"]:
        book = books.get(book_id)
        if book:
            print(f"  {book_id}: {book['title']} by {book['author']}")


# Prints the whole-library report
def library_report(books, members):
    if not books:
        print("The catalogue is empty.")
        return

    total, available = library_totals(books)
    on_loan = total - available

    print(f"Number of titles: {len(books)}")
    print(f"Total copies: {total}")
    print(f"Copies available: {available}")
    print(f"Copies out on loan: {on_loan}")

    top_id, top_count = most_borrowed(books)
    top_book = books[top_id]
    print(f"Most-borrowed book: {top_id}: {top_book['title']} ({top_count} times borrowed)")

    print(f"Registered members: {len(members)}")

    at_limit = [member_id for member_id, member in members.items() if len(member["borrowed"]) >= 3]
    if at_limit:
        print("Members at the 3-book limit: " + ", ".join(at_limit))
    else:
        print("Members at the 3-book limit: none")


# ---- main program ----

books = {}
members = {}

next_book_number = 1
next_member_number = 1


while True:
    print("===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add a book")
    print("2. Register a member")
    print("3. Borrow a book")
    print("4. Return a book")
    print("5. Search the catalogue")
    print("6. Member summary")
    print("7. Library report")
    print("8. Exit")

    choice = input("Choose an option (1-8): ").strip()

    if choice == "1":
        add_book(books)
    elif choice == "2":
        register_member(members)
    elif choice == "3":
        borrow_book(books, members)
    elif choice == "4":
        return_book(books, members)
    elif choice == "5":
        search_catalogue(books)
    elif choice == "6":
        member_summary(books, members)
    elif choice == "7":
        library_report(books, members)
    elif choice == "8":
        print("Goodbye!")
        break
    else:
        print("Invalid choice, please enter 1-8.")