n = int(input("Entrez un entier : "))

facteurs = []   
diviseur = 2    

while n > 1:
    if n % diviseur == 0:      
        facteurs.append(diviseur)
        n //= diviseur         
    else:
        diviseur += 1

print("Décomposition en facteurs premiers :", " × ".join(map(str, facteurs)))