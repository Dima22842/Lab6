import csv
import random


class Book:
    def __init__(self, title, author, year, price):
        self.title = title
        self.author = author
        self.year = year
        self.price = float(price.replace(',', '.'))


    def __repr__(self):
        return f"{self.author}. {self.title} - {self.year}"


def read_books(file_name):
    books = []
    with open(file_name, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file, delimiter=';')
        for row in reader:
            book = Book(row['Book-Title'], row['Book-Author'], row['Year-Of-Publication'], row['Price'])
            books.append(book)
    return books


def count_long_titles(books):
    count = 0
    for book in books:
        if len(book.title) > 30:
            count += 1
    return count


def search_by_author(books, author):
    for book in books:
        if author.lower() in book.author.lower() and book.price <= 150:
            print(f"{book.title} - {book.price}")




def save_bibliography(books, filename):
    selected = random.sample(books, 20)
    with open(filename, 'w', encoding='utf-8') as file:
        for i, book in enumerate(selected, start=1):
            file.write(f"{i}. {book}\n")


books = read_books('books-en.csv')

print("1. Названий длиннее 30 символов:", count_long_titles(books))

author = input("\n2. Введите автора: ")
search_by_author(books, author)

save_bibliography(books, 'books.txt')
print("\n3. 20 книг сохранено")
