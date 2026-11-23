# TP 2 : ticket de caisse d'une boutique (un seul article par ticket).
NOM_BOUTIQUE = "ALIMENTATION AL BARAKA"
TAUX_REMISE = 5  # remise des clients fidèles, en pourcentage
LARGEUR = 36

# Partie A : saisie
nom_client = " ".join(input("Nom du client : ").split()).title()
nom_article = input("Nom de l'article : ").strip().upper()
prix_unitaire = int(input("Prix unitaire (FCFA) : "))
quantite = int(input("Quantité : "))

# Partie B : calculs
montant_brut = prix_unitaire * quantite
# On utilise // (division entière) pour que la remise soit un nombre entier
# de francs : // ne garde que la partie entière du quotient, sans décimales.
remise = montant_brut * TAUX_REMISE // 100
net_a_payer = montant_brut - remise

# Montants écrits avec une espace comme séparateur de milliers
prix_txt = f"{prix_unitaire:_} FCFA".replace("_", " ")
brut_txt = f"{montant_brut:_} FCFA".replace("_", " ")
remise_txt = f"{remise:_} FCFA".replace("_", " ")
net_txt = f"{net_a_payer:_} FCFA".replace("_", " ")

# Partie C : affichage du ticket
print("=" * LARGEUR)
print(" " * 8 + NOM_BOUTIQUE)
print("=" * LARGEUR)
print(f"Client : {nom_client}")
print("-" * LARGEUR)
print(f"{'Article':<20}: {nom_article}")
print(f"{'Prix unitaire':<20}:{prix_txt:>15}")
print(f"{'Quantité':<20}:{quantite:>10}")
print(f"{'Montant brut':<20}:{brut_txt:>15}")
print(f"{'Remise (' + str(TAUX_REMISE) + ' %)':<20}:{remise_txt:>15}")
print("-" * LARGEUR)
print(f"{'NET À PAYER':<20}:{net_txt:>15}")
print("=" * LARGEUR)
print("  Jazakoumoullahou Khayran !")
