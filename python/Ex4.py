
n = int(input("Entrez un nombre entier : "))
somme = 0

for chiffre in str(n):
    somme += int(chiffre)

print("La somme des chiffres est :", somme)

if somme % 3 == 0:
    print("La somme est divisible par 3.")
else:
    print("La somme n'est pas divisible par 3.")
