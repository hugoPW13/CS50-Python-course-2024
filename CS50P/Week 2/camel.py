# Poner en camelCase lapalabra que quiero trasnformar
name = input ("camelCase: ")

# Imprimir resultado
print("sanke_case: ", end="")

for snake in name:
    if snake.isupper():
        print("_" + snake.lower(), end="")
    else:
        print(snake, end="")
print()



