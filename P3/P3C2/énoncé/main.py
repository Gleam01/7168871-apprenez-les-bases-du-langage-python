# Écrivez votre code ici !
from bs4 import BeautifulSoup

with open("index.html", "r") as file:
    soup = BeautifulSoup(file.read(), 'html.parser')
    titre = soup.title
    print(f'Titre de la page (<title> ): {titre}')

    texte_balise_h1 = soup.find(id="titre")
    print(f'Texte de la balise <h1> avec ID "titre": {texte_balise_h1}')

    products = soup.select('li.product')
    formated_products = []
    for product in products:
        price = str(product.select('p.price')[0].string).split(':')[1].lstrip()
        formated_products.append({
            "nom": product.h2.string,
            "prix": str(product.select('p.price')[0].string).split(':')[1].lstrip(),
            "description": str(product.select('p:not(.price)')[0].string).split(':')[1].lstrip()
        })
    print(f'Informations sur les produits: {formated_products}')

    for product in formated_products:
        price_to_dollar = float(product['prix'][:len(price) - 1]) * 1.2
        product['prix'] = f'{price_to_dollar}$'
    print(f'Informations sur les produits avec le prix converti en $: {formated_products}')
