import re

def is_palindrome(text: str) -> bool:
    cleaned = re.sub(r"[^a-z0-9]", "", text.lower())
    return cleaned == cleaned[::-1]

def main():
    text = input("Enter text: ")
    print("Palindrome" if is_palindrome(text) else "Not a palindrome")

if __name__ == "__main__":
    main()
