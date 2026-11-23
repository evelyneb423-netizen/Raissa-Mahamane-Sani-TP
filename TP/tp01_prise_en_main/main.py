# Calcul de la moyenne pondérée d'un module et décision de validation.
POIDS_CC = 0.2
POIDS_PROJET = 0.2
POIDS_EXAMEN = 0.6
SEUIL_VALIDATION = 10

module = "Programmation Python"
note_cc = 13.5
note_projet = 16
note_examen = 11

moyenne = note_cc * POIDS_CC + note_projet * POIDS_PROJET + note_examen * POIDS_EXAMEN

print("Module :", module)
print("Contrôle continu :", note_cc)
print("Projet :", note_projet)
print("Examen :", note_examen)
print("Moyenne pondérée :", moyenne)

if moyenne >= SEUIL_VALIDATION:
    print("Le module est validé.")
else:
    print("Le module n'est pas validé.")
