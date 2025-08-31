# Base Class
class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def read(self):
        print(f"Reading '{self.title}' by {self.author}")

# Inheritance
class ComicBook(Book):
    def __init__(self, title, author, pages, hero):
        super().__init__(title, author, pages)
        self.hero = hero

    # Polymorphism
    def read(self):
        print(f"Enjoying the comic '{self.title}' with hero {self.hero}! ")


class Dog:
    def move(self):
        print("The dog runs ")

class Bird:
    def move(self):
        print("The bird flies ")

class Fish:
    def move(self):
        print("The fish swims ")

# Polymorphism
animals = [Dog(), Bird(), Fish()]

for animal in animals:
    animal.move()
