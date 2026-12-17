def main():
    inventory = {"notebook": 12, "pen": 30, "folder": 8}
    inventory["marker"] = 15
    inventory["pen"] -= 5
    for item, quantity in inventory.items():
        print(f"{item}: {quantity}")

if __name__ == "__main__":
    main()
