def main():
    name = input("Enter your name: ").strip()
    print(f"Welcome, {name or 'Guest'}!")

if __name__ == "__main__":
    main()
