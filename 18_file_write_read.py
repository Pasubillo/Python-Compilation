from pathlib import Path

def main():
    file_path = Path("notes.txt")
    try:
        file_path.write_text("Python file handling example\n", encoding="utf-8")
        print(file_path.read_text(encoding="utf-8"), end="")
    except OSError as error:
        print(f"File error: {error}")

if __name__ == "__main__":
    main()
