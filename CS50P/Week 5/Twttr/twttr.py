def main():
    word = input("Input: ")
    shortened_word = shorten(word)
    print("Output:", shortened_word)

def shorten(word):
    vowels = "aeiouAEIOU"
    # Return a new string with all vowels omitted
    return ''.join(char for char in word if char not in vowels)

if __name__ == "__main__":
    main()
