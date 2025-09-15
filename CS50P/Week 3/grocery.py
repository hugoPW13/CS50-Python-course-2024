d = {}

while True:
    try:
        lista = input().lower()

        if lista in d:
            d[lista] += 1
        else:
            d[lista] = 1
    except EOFError:
        for key in sorted(d.keys()):
            print(d[key], key.upper())
        break
