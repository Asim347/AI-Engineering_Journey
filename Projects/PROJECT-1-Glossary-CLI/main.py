
from src.glossary import load_glossary, search_item, display_glossary, search_category

data = load_glossary("data/glossary.csv")

while True:
    print("\n===== GLOSSARY CLI =====")
    print("1. Search a term")
    print("2. Display all terms")
    print("3. Search by category")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        search = input("Enter term to search: ")
        result = search_item(data, search)

        if result:
            print("\nTerm:", result["term"])
            print("Definition:", result["definition"])
            print("Category:", result["category"])
        else:
            print("Term not found!")

    elif choice == "2":
        display_glossary(data)

    elif choice == "3":
        category = input("Enter category: ")
        results = search_category(data, category)

        if results:
         display_glossary(results)
        else:
         print("No terms found in this category!")

    elif choice == "4":
       print("Goodbye!")
       break

    else:
        print("Invalid choice! Try again.")
