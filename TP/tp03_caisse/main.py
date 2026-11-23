# TP 3 : caisse avec plusieurs articles, remise et mode de paiement.
SEUIL_REMISE_1 = 20000
SEUIL_REMISE_2 = 50000
TAUX_REMISE_1 = 0.05
TAUX_REMISE_2 = 0.10
TAUX_FRAIS_MOBILE = 0.01
LARGEUR = 50

total = 0
nombre_articles = 0

print("=" * LARGEUR)
print("CAISSE - Saisie des articles")
print("(valider un nom vide pour terminer)")
print("=" * LARGEUR)

# Partie A : saisie des articles
nom = input("Nom de l'article : ").strip()
while nom != "":
    prix = int(input("Prix unitaire (FCFA) : "))
    quantite = int(input("Quantité : "))
    if prix <= 0 or quantite <= 0:
        print("Prix ou quantité invalide, article ignoré.")
    else:
        montant = prix * quantite
        total += montant
        nombre_articles += 1
        print(f"{nom:<18}{quantite:>4} x{prix:>8}{montant:>14}")
    nom = input("Nom de l'article : ").strip()

if nombre_articles == 0:
    print("Aucun article saisi, pas de ticket.")
else:
    # Partie B : remise selon le montant total
    if total >= SEUIL_REMISE_2:
        taux_remise = TAUX_REMISE_2
    elif total >= SEUIL_REMISE_1:
        taux_remise = TAUX_REMISE_1
    else:
        taux_remise = 0
    remise = round(total * taux_remise)
    net = total - remise
    frais = 0

    # Partie C : mode de paiement
    mode = input("Mode de paiement (E = espèces, M = mobile, C = crédit) : ").strip().upper()
    while mode not in ("E", "M", "C"):
        print("Réponse invalide, tapez E, M ou C.")
        mode = input("Mode de paiement (E = espèces, M = mobile, C = crédit) : ").strip().upper()

    match mode:
        case "E":
            print("Paiement en espèces.")
        case "M":
            frais = round(net * TAUX_FRAIS_MOBILE)
            net = net + frais
            print("Paiement mobile : des frais de 1 % sont ajoutés.")
        case "C":
            print("Le montant est inscrit au cahier du client.")

    # Récapitulatif
    print("=" * LARGEUR)
    print(f"{'Nombre articles':<30}{nombre_articles:>10}")
    print(f"{'Montant brut':<30}{total:>10} FCFA")
    print(f"{'Remise':<30}{remise:>10} FCFA")
    print(f"{'Frais':<30}{frais:>10} FCFA")
    print("-" * LARGEUR)
    print(f"{'NET À PAYER':<30}{net:>10} FCFA")
    print("=" * LARGEUR)
