"""TP 5 : gestion du stock d'une boutique."""

type Article = tuple[str, int, int]  # (nom, prix_unitaire, quantite)

SEUIL_COMMANDE = 5
LARGEUR = 56


def creer_stock_initial() -> list[Article]:
    """Renvoie le stock de départ : six articles, dont deux sous le seuil de 5."""
    return [
        ("riz", 600, 40),
        ("sucre", 850, 25),
        ("huile", 1500, 12),
        ("lait", 500, 3),
        ("savon", 250, 60),
        ("thé", 400, 2),
    ]


def afficher_stock(stock: list[Article]) -> None:
    """Affiche le stock en colonnes : numéro, nom, prix, quantité, valeur."""
    print("-" * LARGEUR)
    print(f"{'N°':<4}{'Article':<14}{'Prix':>10}{'Quantité':>10}{'Valeur':>14}")
    print("-" * LARGEUR)
    for numero, (nom, prix, quantite) in enumerate(stock, start=1):
        print(f"{numero:<4}{nom:<14}{prix:>10}{quantite:>10}{prix * quantite:>14}")
    print("-" * LARGEUR)


def valeur_totale(stock: list[Article]) -> int:
    """Renvoie la valeur de tout le stock (somme des prix multipliés par les quantités)."""
    total = 0
    for _, prix, quantite in stock:
        total += prix * quantite
    return total


def articles_a_commander(stock: list[Article], seuil: int) -> list[str]:
    """Renvoie les noms des articles dont la quantité est inférieure au seuil."""
    return [nom for nom, _, quantite in stock if quantite < seuil]


def valeur_article(article: Article) -> int:
    """Renvoie la valeur d'un article (prix multiplié par quantité)."""
    return article[1] * article[2]


def trier_par_valeur(stock: list[Article]) -> list[Article]:
    """Renvoie une nouvelle liste triée de la plus grande valeur à la plus petite.

    Le stock reçu n'est pas modifié.
    """
    return sorted(stock, key=valeur_article, reverse=True)


def chercher(stock: list[Article], nom: str) -> int | None:
    """Renvoie la position de l'article portant ce nom (sans tenir compte des
    majuscules), ou None s'il n'existe pas."""
    for position, article in enumerate(stock):
        if article[0].lower() == nom.strip().lower():
            return position
    return None


def ajouter_article(stock: list[Article], article: Article) -> None:
    """Ajoute l'article au stock, sauf si un article du même nom existe déjà.

    Cette fonction modifie la liste reçue.
    """
    if chercher(stock, article[0]) is None:
        stock.append(article)


def vendre(stock: list[Article], nom: str, quantite: int) -> bool:
    """Diminue la quantité de l'article vendu et renvoie True.

    Renvoie False si l'article est inconnu ou si la quantité en stock est
    insuffisante. Attention : cette fonction modifie la liste reçue.
    """
    position = chercher(stock, nom)
    if position is None:
        return False
    nom_article, prix, quantite_stock = stock[position]
    if quantite <= 0 or quantite > quantite_stock:
        return False
    # Un tuple ne se modifie pas : on remplace tout le tuple par un nouveau.
    stock[position] = (nom_article, prix, quantite_stock - quantite)
    return True


def afficher_menu() -> None:
    """Affiche le menu principal."""
    print()
    print("=== GESTION DU STOCK ===")
    print("1. Afficher le stock")
    print("2. Afficher le stock trié par valeur")
    print("3. Lister les articles à commander")
    print("4. Enregistrer une vente")
    print("5. Ajouter un article")
    print("0. Quitter")


def main() -> None:
    """Lance le menu de gestion du stock."""
    stock = creer_stock_initial()
    choix = ""
    while choix != "0":
        afficher_menu()
        choix = input("Votre choix : ").strip()
        match choix:
            case "1":
                afficher_stock(stock)
                print(f"Valeur totale du stock : {valeur_totale(stock)} FCFA")
            case "2":
                afficher_stock(trier_par_valeur(stock))
            case "3":
                a_commander = articles_a_commander(stock, SEUIL_COMMANDE)
                if a_commander:
                    print("Articles à commander :", ", ".join(a_commander))
                else:
                    print("Aucun article à commander.")
            case "4":
                nom = input("Nom de l'article vendu : ")
                quantite = int(input("Quantité vendue : "))
                if vendre(stock, nom, quantite):
                    print("Vente enregistrée.")
                else:
                    print("Vente impossible (article inconnu ou stock insuffisant).")
            case "5":
                nom = input("Nom du nouvel article : ").strip()
                prix = int(input("Prix unitaire : "))
                quantite = int(input("Quantité : "))
                if chercher(stock, nom) is None:
                    ajouter_article(stock, (nom, prix, quantite))
                    print("Article ajouté.")
                else:
                    print("Cet article existe déjà.")
            case "0":
                print("Au revoir.")
            case _:
                print("Choix invalide.")


if __name__ == "__main__":
    main()
