from analyzer import analyze_password
from generator import generate_password
from database import init_db, save_password, password_used_before

def display(password):
    result = analyze_password(password)

    print("\n========== PASSWORD ANALYSIS ==========")
    print("Password:", password)
    print("Strength:", result["strength"])
    print("Score:", result["score"], "/7")

    print("\nChecks:")
    for c in result["checks"]:
        print("-", c)

    print("\nSuggestions:")
    for f in result["feedback"]:
        print("-", f)

def main():
    init_db()

    while True:
        print("\n===== PASSWORD STRENGTH ANALYZER =====")
        print("1. Analyze Password")
        print("2. Generate Password")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            password = input("Enter password: ")

            if password_used_before(password):
                print("\nWARNING: You have used this password before!")

            display(password)

            save = input("\nSave password? (y/n): ")
            if save.lower() == "y":
                save_password(password)
                print("Saved successfully")

        elif choice == "2":
            length = int(input("Enter length: "))
            print("Generated Password:", generate_password(length))

        elif choice == "3":
            break

        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()