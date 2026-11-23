TP 1 - Prise en main de Python
Nom : Raissa Mahamane Sani


Partie A, question 2

Relevez le résultat des commandes uv --version et uv python list --only-installed.

Réponse :
uv --version donne : uv 0.11.32
uv python list --only-installed donne : cpython-3.14.6-linux-x86_64-gnu
Donc uv et Python 3.14 sont bien installés sur ma machine.


Partie B, question 2

La valeur de 2 puissance 64 aurait-elle tenu dans un unsigned long de 64 bits en C ? Justifiez.

Réponse :
Non. Un unsigned long de 64 bits va de 0 jusqu'à 2^64 - 1, c'est-à-dire 18446744073709551615. Or 2^64 vaut 18446744073709551616, donc c'est 1 de plus que le maximum. En C il y aurait un débordement. En Python il n'y a pas de problème parce que les entiers n'ont pas de taille maximale.


Partie B, question 3

Tapez print("As-Salamou Aleykoum !) en oubliant volontairement le guillemet fermant. Quel est le type de l'erreur ?

Réponse :
C'est une SyntaxError (unterminated string literal), parce que la chaîne de caractères n'est pas fermée.


Partie D, question 1

Dans votre script, provoquez successivement une SyntaxError, une IndentationError et une NameError. Pour chacune, notez la dernière ligne du message et le numéro de ligne indiqué, puis corrigez.

Réponse :
SyntaxError : j'ai enlevé la parenthèse fermante à la fin du print de la moyenne. Python indique la ligne 18 et la dernière ligne du message est : SyntaxError: '(' was never closed. J'ai corrigé en remettant la parenthèse.

IndentationError : j'ai mis des espaces au début d'un print. Python indique la ligne 15 et la dernière ligne du message est : IndentationError: unexpected indent. J'ai corrigé en enlevant les espaces.

NameError : j'ai écrit moyene au lieu de moyenne dans le if. Python indique la ligne 20 et la dernière ligne du message est : NameError: name 'moyene' is not defined. Did you mean: 'moyenne'? J'ai corrigé en écrivant moyenne.
