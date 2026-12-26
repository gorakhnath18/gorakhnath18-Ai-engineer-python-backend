"""A small command-line toolkit for exploring and transforming text."""

from collections import Counter


def show_summary(text: str) -> None:
    """Print useful facts about the supplied text."""
    words = text.split()
    print("\nText summary")
    print(f"Characters: {len(text)}")
    print(f"Characters (without spaces): {len(''.join(text.split()))}")
    print(f"Words: {len(words)}")
    print(f"Unique characters: {len(set(text))}")
    print(f"Most common character: {Counter(text).most_common(1)[0][0]!r}" if text else "Most common character: none")


def run_tool(choice: str, text: str) -> bool:
    """Run one menu action. Return False when the user wants to quit."""
    if choice == "1":
        print(f"\nUppercase: {text.upper()}")
    elif choice == "2":
        print(f"\nLowercase: {text.lower()}")
    elif choice == "3":
        print(f"\nTitle case: {text.title()}")
    elif choice == "4":
        show_summary(text)
    elif choice == "5":
        term = input("Text to find: ")
        if not term:
            print("Please enter at least one character to find.")
        else:
            position = text.find(term)
            print(f"\nFirst match at index {position}." if position >= 0 else "\nNo match found.")
    elif choice == "6":
        old = input("Text to replace: ")
        if not old:
            print("Please enter at least one character to replace.")
        else:
            new = input("Replace it with: ")
            print(f"\nResult: {text.replace(old, new)}")
    elif choice == "7":
        separator = input("Separator (leave blank to split on whitespace): ")
        parts = text.split(separator or None)
        print("\nParts:")
        for number, part in enumerate(parts, start=1):
            print(f"  {number}. {part}")
    elif choice == "8":
        return False
    else:
        print("Choose a number from 1 to 8.")
    return True


def main() -> None:
    print("String Toolkit")
    text = input("Enter a line of text: ")

    options = (
        ("1", "Convert to uppercase"),
        ("2", "Convert to lowercase"),
        ("3", "Convert to title case"),
        ("4", "Show text summary"),
        ("5", "Find text"),
        ("6", "Replace text"),
        ("7", "Split text"),
        ("8", "Quit"),
    )

    while True:
        print("\n" + "\n".join(f"{number}. {label}" for number, label in options))
        if not run_tool(input("\nChoose an option: ").strip(), text):
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()
