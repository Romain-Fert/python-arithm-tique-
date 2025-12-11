n = int(input("Entrez un entier : "))

if n <= 1:
    print("Pas premier, par définition.")
else:

    premier = True
    for i in range(2, n + 1):
        if n % i == 0:
            if i != n:
                print("Pas premier, divisible par", i)
                premier = False
                break
    if premier:
        print("Premier")