import emoji

feliz = input("Input: ")

triste = emoji.emojize(feliz, language = 'alias')

print("Output:", triste)
