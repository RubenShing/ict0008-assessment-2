from datetime import date

from src.book import Book


def main():
    added_on = date(2026, 11, 19)
    valid_cases = (
        ("The Hobbit", "J.R.R. Tolkien", "9780547928227", True, added_on),
        ("The Two Towers", "J.R.R. Tolkien", "9780547928203", False, added_on),
        ("The Silmarillion", "J.R.R. Tolkien", "9780618391110", True, added_on),
    )

    print("CORRECT INITIALISATION - expected: all five details stored as entered")
    books = []
    for details in valid_cases:
        book = Book(*details)
        books.append(book)
        actual = (book.title, book.author, book.isbn, book.available, book.date_added)
        result = "PASS" if actual == details else "FAIL"
        print(f"[{result}] {book.title} | {book.author}")
        print(f"       ISBN {book.isbn!r} | Available {book.available!r} | Date added {book.date_added}")

    invalid_cases = (
        ("isbn", "ISBN", ("The Hobbit", "J.R.R. Tolkien", 9780547928227, True, added_on)),
        ("available", "Availability", ("The Two Towers", "J.R.R. Tolkien", "9780547928203", "False", added_on)),
        ("date_added", "Date added", ("The Silmarillion", "J.R.R. Tolkien", "9780618391110", True, "not a date")),
    )

    print("\nINCORRECT INITIALISATION - expected: invalid value rejected")
    for field, label, details in invalid_cases:
        try:
            book = Book(*details)
        except (TypeError, ValueError) as error:
            print(f"[PASS] {details[0]} | {label} rejected ({error})")
        else:
            value = getattr(book, field)
            print(f"[FAIL] {details[0]} | {label} {value!r} accepted as {type(value).__name__}")

    hobbit, two_towers, silmarillion = books
    expected_isbns = ["9780547928203", "9780547928227", "9780618391110"]
    sorting_cases = (
        ("Ascending", [two_towers, hobbit, silmarillion]),
        ("Descending", [silmarillion, hobbit, two_towers]),
        ("Mixed", [hobbit, silmarillion, two_towers]),
    )

    print("\nISBN sorting results")
    for description, book_list in sorting_cases:
        before = [book.isbn for book in book_list]
        Book.sortBookData(book_list)
        after = [book.isbn for book in book_list]
        result = "PASS" if after == expected_isbns else "FAIL"
        print(f"{description}: {result}")
        print(f"  Before: {', '.join(before)}")
        print(f"  After:  {', '.join(after)}")


if __name__ == "__main__":
    main()
