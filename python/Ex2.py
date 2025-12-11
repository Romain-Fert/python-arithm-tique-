# Exercice 1 : Opérations fondamentales
# Le programme demande deux entiers a et b et affiche les résultats des opérations
a = int(input("entrez une valeur : "))
b = int(input("entrez une valeur : "))

print("a + b =", a + b)       # Addition
print("a - b =", a - b)       # Soustraction
print("a * b =", a * b)       # Multiplication
print("a / b =", a / b)       # Division décimale
print("a // b =", a // b)     # Quotient entier
print("a % b =", a % b)       # Reste de la division10

# Exercice 2 : Valeur absolue sans utiliser abs()
n = int(input("Entrez un nombre : "))

if n < 0:
    valeur_absolue = -n   # Multiplie par -1 si négatif
else:
    valeur_absolue = n    # Sinon on garde la valeur

print("La valeur absolue est :", valeur_absolue)