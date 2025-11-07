montant_initial = 5000  
taux_rendement = 0.017
total = montant_initial * taux_rendement
print(f'Voici le gain annuel {total}€')
augmentation_capital = montant_initial + 5000
taux_rendement = taux_rendement + 0.02
print(f'L`investisseur a gagné {augmentation_capital * taux_rendement}€')
nouveau_capital = augmentation_capital * 0.9
print(f'Le capital est de {nouveau_capital}€')
taux_rendement = taux_rendement - 0.01
print(f'Le taux de rendement et de {taux_rendement}€')
print(f'le nouveau montant total est de {taux_rendement * nouveau_capital}€')