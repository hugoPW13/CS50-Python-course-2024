def einstein(m):
    c = 300000000
    E = m * c**2
    return E

m = int(input("m: "))
E = einstein(m)
print(E)
