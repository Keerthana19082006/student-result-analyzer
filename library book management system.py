
catalog = {}
borrowed_books = []
members = set()


catalog[1] = ("Python", "John", 2020)
catalog[2] = ("Java", "David", 2021)
catalog[3] = ("C++", "James", 2022)
catalog[4] = ("AI", "Andrew", 2023)

members.add(101)
members.add(102)
members.add(103)
members.add(101)  

borrowed_books.append(1)
borrowed_books.append(2)
borrowed_books.remove(1)

print("Available Books:")

for book_id in catalog:
    if book_id not in borrowed_books:
        print(book_id, catalog[book_id])

print("Members:", members)
print("Borrowed Books:", borrowed_books)
