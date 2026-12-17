from collections import Counter
import re

def main():
    sentence = "Code more, code better; learn more."
    words = re.findall(r"[a-z]+", sentence.lower())
    for word, count in Counter(words).most_common():
        print(f"{word}: {count}")

if __name__ == "__main__":
    main()
