"""
Concepts We Are Practicing:
- Functions
- Loops and Menu-Driven Programs
- Lists and Data Filtering
- Dictionaries
- Counter (from collections)

Modules and Libraries:
- API Requests (requests)
- Text Processing (re - regular expressions)
"""

"""
Author: Logan Gonzalez
GitHub Link: https://github.com/lgonzalez59-afk/book-analyzer
Project: Book Analyzer (CS I Project)
Extra credit: I have fixed the bugs in line no: 79 (the print inside plot_results was indented wrong,
              so the program crashed with an IndentationError before it could even start) and
              line no: 147 (print(raw_text) printed the entire book to the screen before the chart).
              I also made clean_text remove HTML tags, because the starting Moby Dick link is an
              .html page, so tag names like "div" and "span" were being counted as words.
              I implemented a new feature: if choice == '6', a word search will be executed
              (it counts how many times any word or phrase appears in a book from the library).
"""

import requests
import re
from collections import Counter


# -----------------------------
# INITIAL DATA
# -----------------------------

my_library = {
    "moby dick": "https://gutenberg.net.au/ebooks/z00015.html",
    "pride and prejudice": "https://www.gutenberg.org/files/1342/1342-0.txt"
}

# TODO 3: Read stop words from a file instead; this file "EN-Stopwords" contains thousands stop words(2 points)
def load_stop_words(filename):
    """Read the stop words file (one word per line) and return the words as a set."""
    stop_words = set()
    try:
        with open(filename, "r", encoding="utf-8", errors="ignore") as file:
            for line in file:
                word = line.strip().lower()
                if word != "":
                    stop_words.add(word)
    except FileNotFoundError:
        # Backup list so the program still works if the file is missing
        print(f"Warning: '{filename}' was not found. Using a small built-in list instead.")
        stop_words = {"the", "and", "to", "of", "in", "i", "a", "it", "that", "was"}
    return stop_words


STOP_WORDS = load_stop_words("EN-Stopwords.txt")

# -----------------------------
# HELPER FUNCTIONS
# -----------------------------
def normalize(text):
    """Remove extra spaces and ignore case, so '  The   Hobbit ' becomes 'the hobbit'."""
    return " ".join(text.split()).lower()


def find_book(title):
    """Return the library key that matches the title (ignoring case and extra spaces), or None."""
    title = normalize(title)
    for key in my_library:
        if normalize(key) == title:
            return key
    return None


def strip_html(raw_text):
    """Remove HTML tags, scripts/styles, and entities (like &nbsp;) so only the book's words are left."""
    text = re.sub(r"(?is)<(script|style).*?</\1>", " ", raw_text)
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"&#?\w+;", " ", text)
    return text

# -----------------------------
# FETCH BOOK
# -----------------------------
def fetch_book(url):
    """Download text from a URL."""
    # TODO 4: Handle exceptions (network errors, invalid URLs, etc.) (1 point)
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.text
    except requests.exceptions.RequestException as error:
        print(f"Error occurred: {error}")
        return None

# -----------------------------
# CLEAN TEXT
# -----------------------------
def clean_text(raw_text):
    """Lowercase text and remove punctuation."""
    text = strip_html(raw_text)
    return re.findall(r'\b[a-z]{3,}\b', text.lower())

# -----------------------------
# ANALYZE TEXT
# -----------------------------
def analyze_text(words):
    """Remove stop words and count frequencies."""
    filtered_words = []
    for w in words:
        if w not in STOP_WORDS and len(w) > 2:   #checking len(w)> 2 to remove tiny words((is, to, at))
            filtered_words.append(w)

    return Counter(filtered_words).most_common(10)



# -----------------------------
# VISUALIZATION (BAR CHART)
# -----------------------------
# TODO 5: Implement the following function (2 points)
def plot_results(stats, title):
    """Create a bar chart of word frequencies."""
    print(f"\n--- Top 10 Words in {title} ---")
    if not stats:
        print("No words found to chart.")
        return

    max_count = stats[0][1]   # the most common word is first, so it gets the longest bar
    for word, count in stats:
        bar_length = int(count / max_count * 40)   # scale every bar so the longest one is 40 blocks
        bar = "█" * bar_length
        print(f"{word:<12} | {bar} ({count})")

# -----------------------------
# MENU SYSTEM
# -----------------------------
def main():
    while True:
        print("\n--- LIBRARY MANAGER ---")
        print(f"Current Books: {list(my_library.keys())}")
        print("1. Add New Book")
        print("2. Remove Book")
        print("3. Update Book URL")
        print("4. Analyze a Book")
        print("5. Exit")
        print("6. Search for a Word in a Book")

        choice = input("\nSelect (1-6): ").strip()

        if choice == '1':
            # Add new books to the dictionary (use this website: https://www.gutenberg.org/browse/scores/top)
            # TODO 1.1: Normalize input by removing extra spaces and ignoring case.
                # (e.g., " The Hobbit " (with space) and "the hobbit" should be treated as the same book.) (1 point)
            name = " ".join(input("Enter Book Title: ").split())
            url = input("Enter Gutenberg .txt URL: ").strip()

            # TODO 1.2: Validate that the Book title or URL is not empty (1 point)
            if name == "" or url == "":
                print("Error: Book title or URL cannot be empty.")
            # TODO 1.3: Prevent duplicate book names (1 point)
            elif find_book(name) is not None:
                print(f"Error: '{name}' already exists in the library.")
            else:
                my_library[normalize(name)] = url
                print(f"'{name}' added.")

        elif choice == '2':
            # Remove books from the dictionary
            name = input("Enter title to remove: ").strip().lower()
            #TODO 2: Handle missing books—check if the title exists before trying to delete it.(2 points)
            target_key = find_book(name)
            if target_key is None:
                print("Book not found.")
            else:
                del my_library[target_key]
                print(f"'{target_key.title()}' removed.")

        elif choice == '3':
            # UPDATE OPERATION
            name_input = input("Enter the book title to update: ").strip().lower()
            target_key = find_book(name_input)   # None if we don't find it

            if target_key:
                print(f"Current URL: {my_library[target_key]}")
                new_url = input("Enter new URL: ").strip()
                if new_url == "":
                    print("Invalid URL. Update cancelled.")
                else:
                    my_library[target_key] = new_url
                    print(f"'{target_key}' updated successfully.")
            else:
                print("Book not found.")

        elif choice == '4':
            name_input = input("Which book to analyze? ").strip().lower()
            target_key = find_book(name_input)

            if target_key:
                url = my_library[target_key]
                print(f"Downloading and analyzing {target_key}...")
                raw_text = fetch_book(url)
                if raw_text:
                    words = clean_text(raw_text)
                    stats = analyze_text(words)
                    plot_results(stats, target_key)
            else:
                print("Error: Book not found.")

        elif choice == '5':
            print("Goodbye!")
            break

        elif choice == '6':
            # EXTRA CREDIT - NEW FEATURE: count how many times a word (or phrase) appears in a book
            name_input = input("Which book to search? ").strip().lower()
            target_key = find_book(name_input)

            if target_key is None:
                print("Error: Book not found.")
            else:
                search_word = normalize(input("Enter a word to search for: "))
                if search_word == "":
                    print("Error: Search word cannot be empty.")
                else:
                    print(f"Downloading and searching {target_key}...")
                    raw_text = fetch_book(my_library[target_key])
                    if raw_text:
                        text = strip_html(raw_text).lower()
                        pattern = r"\b" + re.escape(search_word) + r"\b"
                        count = len(re.findall(pattern, text))
                        print(f"'{search_word}' appears {count} time(s) in {target_key}.")

        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    try:
        main()
    except EOFError:
        # No more input (for example, when zyBooks runs test input) - end the program cleanly
        pass
