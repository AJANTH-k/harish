def show_menu():
    print("\nDictionary Menu:")
    print("1. Add word")
    print("2. Search word")
    print("3. Update word")
    print("4. Delete word")
    print("5. Show all words")
    print("6. Exit")

def main():
    dictionary = {}

    while True:
        show_menu()
        choice = input("Enter your choice (1-6): ")

        if choice == '1':
            word = input("Enter word to add: ").strip()
            meaning = input("Enter meaning: ").strip()
            dictionary[word] = meaning
            print(f" '{word}' added successfully.")

        elif choice == '2':
            word = input("Enter word to search: ").strip()
            if word in dictionary:
                print(f" Meaning of '{word}': {dictionary[word]}")
            else:
                print("x Word not found.")

        elif choice == '3':
            word = input("Enter word to update: ").strip()
            if word in dictionary:
                new_meaning = input("Enter new meani.ng: ").strip()
                dictionary[word] = new_meaning
                print(f" '{word}' updated successfully.")
            else:
                print("x Word not found.")

        elif choice == '4':
            word = input("Enter word to delete: ").strip()
            if word in dictionary:
                del dictionary[word]
                print(f"🗑️ '{word}' deleted successfully.")
            else:
                print("x Word not found.")

        elif choice == '5':
            if dictionary:
                print("\n Dictionary Contents:")
                for word, meaning in dictionary.items():
                    print(f"{word}: {meaning}")
            else:
                print(" Dictionary is empty.")

        elif choice == '6':
            print(" Exiting program. Goodbye!")
            break

        else:
            print(" Invalid choice. Please try again.")

if __name__ == "__main__":
    main()   
