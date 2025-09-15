def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
# Tiene que empezar con dos letras
    if s[0].isalpha() == False and s[1].isalpha == False:
        return False
    if s[0].isalpha() == False:
        return False
# min/max 2/6
    if len(s) < 2 or len(s) >6:
        return False
# El primer número no puede ser 0
    i = 0
    while i < len(s):
        if s[i].isalpha() == False:
            if s[i] == "0":
                return False
            else:
                break
        i += 1

    if s[-1].isdigit() and s[-2].isalpha():
        return False

    for c in s:
        if c in [".", " ", "!", "?"]:
            return False
    return True

if __name__ == "__main__":
    main()
