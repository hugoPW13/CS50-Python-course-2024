import inflect
import sys
p = inflect.engine()

names = []

while True:
    try:
        name = input("Name: ")
        names.append(name)
    except EOFError:
        print()
        break
adieu = p.join(names)
print("Adieu, adieu, to", adieu)

