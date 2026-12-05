# Book Analyzer

My CS 1336 (Computer Science I) final project, written in Python.

It's a menu-driven library manager that keeps a dictionary of books from [Project Gutenberg](https://www.gutenberg.org/). From the menu you can:

1. **Add** a new book (title + link to the book's .txt file)
2. **Remove** a book
3. **Update** a book's link
4. **Analyze** a book: download it, remove the stop words, and print a text bar chart of its top 10 words
5. **Exit**
6. **Search** a book for any word or phrase and count how many times it appears (extra credit feature)

## Example output

~~~
--- Top 10 Words in pride and prejudice ---
elizabeth    | ████████████████████████████████████████ (645)
darcy        | ██████████████████████████ (430)
bennet       | █████████████████████ (339)
~~~

## How to run

Keep `EN-Stopwords.txt` in the same folder as `main.py`, then:

~~~
pip install requests
python main.py
~~~

## Concepts used

Functions, loops and a menu, lists, dictionaries, `Counter`, the `requests` library, regular expressions, reading a file, and exception handling.
