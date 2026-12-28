# Word Frequency Counter

from collections import Counter


def count_words(paragraph):
    """Convert the paragraph to lowercase and count each word."""
    # Split the paragraph into words and remove punctuation.
    words = paragraph.lower().replace(",", " ").replace(".", " ").replace("!", " ")
    words = words.replace("?", " ").replace(";", " ").replace(":", " ").split()

    # Counter creates a dictionary where keys are words and values are counts.
    return Counter(words)


def display_unique_words(word_counts):
    """Display every unique word in alphabetical order."""
    unique_words = sorted(word_counts.keys())
    print("\nUnique words:")
    print(", ".join(unique_words))


def display_most_frequent_word(word_counts):
    """Display the word with the highest frequency."""
    if not word_counts:
        print("\nNo words found.")
        return

    # most_common(1) returns a list containing (word, count).
    word, count = word_counts.most_common(1)[0]
    print(f"\nMost frequent word: '{word}' ({count} times)")


def main():
    paragraph = input("Enter a paragraph: ")
    word_counts = count_words(paragraph)

    print("\nWord frequencies:")
    for word, count in word_counts.items():
        print(f"{word}: {count}")

    display_unique_words(word_counts)
    display_most_frequent_word(word_counts)


if __name__ == "__main__":
    main()