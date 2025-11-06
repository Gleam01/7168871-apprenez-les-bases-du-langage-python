# Ecrivez votre code ici !
nombre1 = input('Entrez le premier nombre: ')
nombre2 = input('Entrez le deuxième nombre: ')

if nombre1.isnumeric() and nombre2.isnumeric():
    nombre1 = int(nombre1)
    nombre2 = int(nombre2)
    operation = input('Quelle opération souhaitez-vous effectuer ? ')
    match operation:
        case '+': 
            resultat = nombre1 + nombre2
            print(f'{nombre1} + {nombre2} = {resultat}')
        case '-': 
            resultat = nombre1 - nombre2
            print(f'{nombre1} - {nombre2} = {resultat}')
        case '*': 
            resultat = nombre1 * nombre2
            print(f'{nombre1} * {nombre2} = {resultat}')
        case '/': 
            if nombre2 != 0:
                resultat = nombre1 / nombre2
                print(f'{nombre1} / {nombre2} = {round(resultat)}')
            else:
                raise SystemExit("Division par 0 impossible !")
        case _: 
            raise SystemExit("Opération invalide")
else:
    raise SystemExit("Fin du programme")

