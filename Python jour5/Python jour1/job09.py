nom = 'Lave-glace ete demoustiquant NORAUTO parfum fruite 5 L'
prix_unitaire = 4.99
quantité_en_stock = 40
print(f'Voici le produit {nom} {prix_unitaire}€ {quantité_en_stock}')
nb_achat = int(input("Combien de produits voulez-vous achetez ? : "))
quantité_en_stock = quantité_en_stock - nb_achat
print(f'Il y a désormé {quantité_en_stock} lave glace')
prix_unitaire = prix_unitaire * 1.10
print(f'Voici le nouveau prix {prix_unitaire}€')
print(f'Voici le produit {nom} {prix_unitaire}€ {quantité_en_stock} lave-glace')
