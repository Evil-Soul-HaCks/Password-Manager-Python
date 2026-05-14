import json
import os
import sys


def load_data(file):
    if os.path.exists(file):
        with open(file, "r") as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return {}
    return {}


def password_input(website, password):

    file = "data.json"

    data = load_data(file)
    # Step 2: add the new key-value pair
    data[website] = password

    # Step 3: write everything back
    with open(file, "w") as f:
        json.dump(data, f, indent=4)


def retreive(website):

    file = "data.json"
    if os.path.exists(file):
        with open(file, "r") as f:
            data = json.load(f)

            try:
                password_ = data[website]
                print(f"Website/app: {website}\n Passoword: {password_}")

            except KeyError:
                print(
                    f"Please input website that u have previously inputed, '{website}' does not exist in database. "
                )

    else:
        print("There is no file 'data.json' meaning no data exists byee..")


while True:
    if os.environ.get("TERM_PROGRAM") == "vscode":
        user_choice = input("What would u like to do right now? (I, R, Q):  ").lower()
        if user_choice == "q":
            print("Thnx for coming bye!!")
            break

        elif user_choice == "i":
            print("--------------------------\n")

            website__ = input("What is the website or app?  ")
            password__ = input("What is the password:  ")

            password_input(website__, password__)

        elif user_choice == "r":
            print("--------------------------\n")

            website_name = input("What is the website or app?  ")
            retreive(website_name)

    elif sys.stdin.isatty():
        print("please give in order (I, R , Q), then website and password if required")
        args = sys.argv[1:]
        user_choice_ = str(args[0]).lower()

        if user_choice_ == "q":
            print("Thnx for coming bye!!")
            break

        elif user_choice_ == "i":
            print("--------------------------\n")

            website_ = str(args[1])
            password_ = str(args[2])

            password_input(website_, password_)

        elif user_choice_ == "r":
            print("--------------------------\n")

            website_name = str(args[1])
            retreive(website_name)

        break


print("Program executed")
