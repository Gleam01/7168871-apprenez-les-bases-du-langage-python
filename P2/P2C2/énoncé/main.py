# Ecrivez votre code ici !
nombres = input('Saisissez une liste de nombres séparés par des virgules (Ex: 1,2,3,4): ')
liste = nombres.split(',')
liste_entiers = []
somme_nombres = 0

for nombre in liste:
    if nombre.isnumeric():
        somme_nombres += int(nombre)
        liste_entiers.append(int(nombre))
    else:
        print('Vous avez entré une valeur qui n\'est pas un entier !')
        raise SystemError('Fin du programme !')

print(f'La somme des nombres entrés est: {somme_nombres}')
moyenne = round(somme_nombres / len(liste_entiers), 2)
print(f'La moyenne des nombres entrés est: {moyenne}')

nombre_nombres_superieure_moyenne = 0

for nombre in liste_entiers:
    if nombre > moyenne:
        nombre_nombres_superieure_moyenne += 1

print(f'Le nombre de nombres supérieurs à la moyenne est: {nombre_nombres_superieure_moyenne}')
