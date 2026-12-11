"""
Exercice 3 : lister les gros fichiers d'un dossier ET de tous ses sous-dossiers,
du plus gros au plus petit.

Résultat attendu (format libre) :
  1200 Ko  Projets/ancien/sauvegarde/backup.zip
   900 Ko  Videos/onboarding.mp4
   ...
"""
import os
from pathlib import Path

dossier = Path(__file__).parent / "gros_fichiers_test"
SEUIL_KO = 100  # un fichier est "gros" s'il dépasse cette taille
gros_fichiers = [] # on va y ranger les gros fichiers trouvés
def get_big_files(dossier):
    for fichier in dossier.iterdir():
        if fichier.is_file():
            size = os.path.getsize(fichier)
            if size > SEUIL_KO * 1024:
                gros_fichiers.append((size, fichier))
        else:
            get_big_files(fichier)


def display_big_files(gros_fichiers):
    sorted_big_files = sorted(gros_fichiers, key=lambda x: x[0], reverse=True)
    for size, fichier in sorted_big_files:
         print(f"{size // 1024:6} Ko  {fichier.relative_to(dossier)}")
#APPEL DE FONCTION
get_big_files(dossier)
display_big_files(gros_fichiers)
