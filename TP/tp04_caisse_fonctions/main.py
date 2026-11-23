"""TP 4 : caisse réorganisée en fonctions."""

SEUIL_REMISE_1 = 20000
SEUIL_REMISE_2 = 50000
TAUX_REMISE_1 = 0.05
TAUX_REMISE_2 = 0.10
TAUX_FRAIS_MOBILE = 0.01
LARGEUR = 50


# Partie A : fonctions de calcul (sans input ni print)
def calculer_taux_remise(montant: int) -> float:
    """Renvoie le taux de remise selon le montant total (0.10, 0.05 ou 0)."""
    if montant >= SEUIL_REMISE_2:
        return TAUX_REMISE_2
    if montant >= SEUIL_REMISE_1:
        return TAUX_REMISE_1
    return 0


def calculer_remise(montant: int) -> int:
    """Renvoie la remise en francs pour un montant donné."""
    return round(montant * calculer_taux_remise(montant))


def calculer_frais(net: int, mode: str) -> int:
    """Renvoie les frais en francs : 1 % du net en paiement mobile (M), sinon 0."""
    if mode == "M":
        return round(net * TAUX_FRAIS_MOBILE)
    return 0


def formater_montant(montant: int) -> str:
    """Renvoie le montant avec une espace entre les milliers, suivi de FCFA."""
    return f"{montant:_}".replace("_", " ") + " FCFA"


# Partie B : fonctions de saisie et d'affichage
def saisir_entier_positif(message: str) -> int:
    """Demande un entier et recommence tant qu'il n'est pas strictement positif."""
    valeur = int(input(message))
    while valeur <= 0:
        print("La valeur doit être strictement positive.")
        valeur = int(input(message))
    return valeur


def saisir_mode_paiement() -> str:
    """Demande le mode de paiement et renvoie "E", "M" ou "C"."""
    question = "Mode de paiement (E = espèces, M = mobile, C = crédit) : "
    mode = input(question).strip().upper()
    while mode not in ("E", "M", "C"):
        print("Réponse invalide, tapez E, M ou C.")
        mode = input(question).strip().upper()
    return mode


def afficher_ligne(article: str, quantite: int, prix_unitaire: int) -> None:
    """Affiche une ligne alignée du ticket : article, quantité, prix, montant."""
    montant = quantite * prix_unitaire
    print(f"{article:<16}{quantite:>4} x{prix_unitaire:>8}{montant:>14}")


def afficher_recapitulatif(
    nombre_articles: int, brut: int, remise: int, frais: int, net: int
) -> None:
    """Affiche le bas du ticket : nombre d'articles, brut, remise, frais et net."""
    print("=" * LARGEUR)
    print(f"{'Nombre articles':<30}{nombre_articles:>20}")
    print(f"{'Montant brut':<30}{formater_montant(brut):>20}")
    print(f"{'Remise':<30}{formater_montant(remise):>20}")
    print(f"{'Frais':<30}{formater_montant(frais):>20}")
    print("-" * LARGEUR)
    print(f"{'NET À PAYER':<30}{formater_montant(net):>20}")
    print("=" * LARGEUR)


# Partie C : programme principal
def main() -> None:
    """Saisit les articles, calcule le net à payer et affiche le ticket."""
    total = 0
    nombre_articles = 0

    print("=" * LARGEUR)
    print("CAISSE - Saisie des articles")
    print("(valider un nom vide pour terminer)")
    print("=" * LARGEUR)

    nom = input("Nom de l'article : ").strip()
    while nom != "":
        prix = saisir_entier_positif("Prix unitaire (FCFA) : ")
        quantite = saisir_entier_positif("Quantité : ")
        afficher_ligne(nom, quantite, prix)
        total += prix * quantite
        nombre_articles += 1
        nom = input("Nom de l'article : ").strip()

    if nombre_articles == 0:
        print("Aucun article saisi, pas de ticket.")
        return

    remise = calculer_remise(total)
    net = total - remise
    mode = saisir_mode_paiement()
    frais = calculer_frais(net, mode)
    net = net + frais

    match mode:
        case "E":
            print("Paiement en espèces.")
        case "M":
            print("Paiement mobile : des frais de 1 % sont ajoutés.")
        case "C":
            print("Le montant est inscrit au cahier du client.")

    afficher_recapitulatif(nombre_articles, total, remise, frais, net)


if __name__ == "__main__":
    main()
