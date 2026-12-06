class Book:
    def __init__(self, title: str, pages: int):
        self.title = title
        self.pages = pages


class BookshelfIterator:
    def __init__(self, books: list):
        self._books = books
        self._index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self._index < len(self._books):
            book = self._books[self._index]
            self._index += 1
            return book
        raise StopIteration


class Bookshelf:
    def __init__(self):
        self._books = []

    def add_book(self, book: Book):
        self._books.append(book)

    def __iter__(self):
        return BookshelfIterator(self._books)


shelf = Bookshelf()
shelf.add_book(Book("Мастер и Маргарита", 480))
shelf.add_book(Book("Преступление и наказание", 672))
shelf.add_book(Book("1984", 328))

for book in shelf:
    print(f"Книга: {book.title} ({book.pages} стр.)")
