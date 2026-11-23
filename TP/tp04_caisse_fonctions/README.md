TP 4 - Caisse avec fonctions
Nom : Raissa Mahamane Sani


Partie D, question 2

Dans le mode interactif, lancé depuis le dossier du projet avec uv run python, tapez from main import calculer_remise, puis appelez la fonction avec trois montants : un sous le premier seuil, un entre les deux, un au-dessus du second. Les résultats sont-ils ceux attendus ? Pourquoi cet essai aurait-il été impossible avec la version du TP précédent ?

Réponse :
J'ai essayé trois montants :
calculer_remise(10000) donne 0
calculer_remise(30000) donne 1500
calculer_remise(60000) donne 6000
Oui, ce sont les résultats attendus : en dessous de 20000 il n'y a pas de remise, entre 20000 et 50000 la remise est de 5 % (1500 pour 30000), et à partir de 50000 elle est de 10 % (6000 pour 60000).
Cet essai aurait été impossible avec le TP précédent parce qu'il n'y avait pas de fonction calculer_remise à importer, tout était écrit directement dans le programme. En plus, importer le fichier aurait lancé tout le programme et il aurait commencé à demander les articles. Maintenant, avec les fonctions et le if __name__ == "__main__", l'import ne lance pas le programme et on peut tester chaque fonction toute seule.
