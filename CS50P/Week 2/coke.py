coca = 50

while coca > 0:
    print(f"Amount Due: {coca}")

    cola = int(input("Insert Coin: "))

    if cola in [25,10,5]:
        coca -= cola

coca_cola = abs(coca)

print(f"Change Owed: {coca_cola}")
