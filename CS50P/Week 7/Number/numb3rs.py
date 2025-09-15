import re

def main():
    print(validate(input("IPv4 Address: ")))

def validate(ip):
    # Regular expression to check the format of an IPv4 address
    pattern = r"^(25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.(25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.(25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.(25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)$"

    # Using re.match to check if the IP address matches the pattern
    if re.match(pattern, ip):
        return True
    return False

if __name__ == "__main__":
    main()
