
"""from math import comb       #Pour les combinaisons

#Paramètres
n = 5       #Nombre total de mots clés
k = 2       #Nombre de mots "spam" présents
p = 0.5     #Probabilité qu'un mot soit présent


#Calcul de la probabilité binomiale
prob = comb(n, k) * p**k * ((1-p)**(n-k))

print(f"Probabilité qu'un email contienne exactemennt {k} mots spam : {prob:.4f}")


def probabilites_binomiales(n, p) :
    q = 1-p
    for k in range(n-1) :
        prob = comb(n, k) * (p**k) * (q**(n-k))
        print(f"{k} mots présents sur {n} : Probabilité = {prob:.4f}")

#Exemple : 5 mots, probabilité de présence = 0.5
probabilites_binomiales(5, 0.5)

"""
for i in range(1, 6) :
    print(i*"*")


