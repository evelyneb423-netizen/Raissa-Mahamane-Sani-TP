TP 5 - Gestion du stock
Nom : Raissa Mahamane Sani


Partie C, question 2

vendre(stock, nom, quantite) -> bool diminue la quantité de l'article et renvoie True, ou renvoie False si l'article est inconnu ou la quantité insuffisante. Un tuple ne se modifiant pas, comment allez-vous mettre à jour la quantité ?

Réponse :
On ne peut pas modifier un tuple, mais on peut modifier la liste. Donc je fabrique un nouveau tuple avec le même nom, le même prix et la nouvelle quantité, et je le mets à la place de l'ancien dans la liste, à la même position. Par exemple : stock[position] = (nom, prix, nouvelle_quantite).


Partie E, question 1

Dans trier_par_valeur, avez-vous utilisé sort ou sorted ? Que se serait-il passé avec l'autre ?

Réponse :
J'ai utilisé sorted, parce qu'il renvoie une nouvelle liste triée et ne change pas le stock. Avec sort, la liste stock aurait été triée sur place, donc modifiée, et en plus sort renvoie None, donc la fonction n'aurait pas renvoyé de liste.


Partie E, question 2

Votre fonction vendre modifie-t-elle la liste reçue ? Qu'indique sa docstring à ce sujet ?

Réponse :
Oui, vendre modifie la liste reçue, parce qu'elle remplace directement le tuple de l'article dans la liste stock qu'on lui donne. La docstring le dit : elle indique que la fonction modifie la liste reçue, et qu'elle renvoie True si la vente est faite et False si l'article est inconnu ou si la quantité est insuffisante.
