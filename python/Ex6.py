a = int(input("Entrez le premier entier a : "))
b = int(input("Entrez le deuxième entier b : "))

while a != b:
    if a > b:
        a = a - b
    else:
        b = b - a

print("Le PGCD est :", a)