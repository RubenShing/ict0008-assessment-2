from datetime import date

from src.book import Book


def main():
    added_on = date(2026, 11, 19)
    valid_cases = (
        ("The Hobbit", "J.R.R. Tolkien", "9780547928227", True, added_on),
        ("The Two Towers", "J.R.R. Tolkien", "9780547928203", False, added_on),
        ("The Silmarillion", "J.R.R. Tolkien", "9780618391110", True, added_on),
    )

    print("Correct book information initialisation")
    for details in valid_cases:
        book = Book(*details)
        actual = (book.title, book.author, book.isbn, book.available, book.date_added)
        result = "PASS" if actual == details else "FAIL"
        print(f"{result}: {actual}")

    invalid_cases = (
        ("ISBN as an integer", ("The Hobbit", "J.R.R. Tolkien", 9780547928227, True, added_on)),
        ("Availability as text", ("The Two Towers", "J.R.R. Tolkien", "9780547928203", "False", added_on)),
        ("Date added as text", ("The Silmarillion", "J.R.R. Tolkien", "9780618391110", True, "not a date")),
    )

    print("\nIncorrect book information initialisation")
    for description, details in invalid_cases:
        try:
            Book(*details)
        except (TypeError, ValueError) as error:
            print(f"PASS: {description} rejected ({error})")
        else:
            print(f"FAIL: {description} accepted")


if __name__ == "__main__":
    main()
