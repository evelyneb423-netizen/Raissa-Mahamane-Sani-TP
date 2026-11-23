TP 2 - Ticket de caisse
Nom : Raissa Mahamane Sani


Partie D, question 1

Que se passe-t-il si l'on saisit 850,5 pour le prix ? Recopiez la dernière ligne du message d'erreur et expliquez-la.

Réponse :
Le programme s'arrête avec une erreur. La dernière ligne du message est :
ValueError: invalid literal for int() with base 10: '850,5'
Cela veut dire que int() n'arrive pas à transformer "850,5" en entier, parce qu'il y a une virgule et une partie décimale. int() accepte seulement les nombres entiers.


Partie D, question 2

Retirez provisoirement la conversion int(...) autour de la saisie de la quantité, et saisissez 6. Le programme s'arrête-t-il ? Sur quelle ligne, et pourquoi pas plus tôt ? Remettez ensuite la conversion.

Réponse :
Oui, le programme s'arrête, mais pas tout de suite. Sans int(), la quantité est la chaîne "6" et pas le nombre 6. La ligne du montant brut (prix_unitaire * quantite) ne donne pas d'erreur, parce qu'en Python un entier multiplié par une chaîne répète la chaîne.
Le programme s'arrête à la ligne 16, celle du calcul de la remise, avec le message :
TypeError: unsupported operand type(s) for //: 'str' and 'int'
Il ne s'arrête pas plus tôt parce que la multiplication entier * chaîne est permise. L'erreur apparaît seulement quand on fait // entre une chaîne et un entier. J'ai ensuite remis la conversion int().
