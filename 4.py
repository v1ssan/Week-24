"""
Make a Book feel like a built-in object using magic methods!

We want our Book class to work naturally with Python features

Step 1
Implement __str__ so printing a book looks like:
    The Hobbit (310 pages)

Step 2
Implement __len__ so that:
    len(book)  -> number of pages

Step 3
Implement __contains__ so that:
    "magic" in book  -> True if the word appears in the text

Hints:
- __str__ should return a string
- __len__ should return an integer
- __contains__ should return True/False
"""

class Book:
    def __init__(self, title, pages, text):
        self.title = title
        self.pages = pages
        self.text = text

    def __str__(self):
        pass # TO COMPLETE

    def __len__(self):
        pass # TO COMPLETE

    def __contains__(self, word):
        pass # TO COMPLETE