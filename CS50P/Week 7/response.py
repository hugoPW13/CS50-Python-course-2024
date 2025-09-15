import validators

def main():
    # Prompt user for email input
    email = input("Email: ")

    # Validate the email address using the validators library
    if validators.email(email):
        print("Valid")
    else:
        print("Invalid")

if __name__ == "__main__":
    main()
