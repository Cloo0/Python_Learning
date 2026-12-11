"""
Exercice 1 : ranger un dossier selon l'extension des fichiers.

Objectif : chaque fichier de "dossier_test" doit être déplacé dans un
sous-dossier qui porte le nom de son extension.
  facture_novembre.pdf  ->  dossier_test/pdf/facture_novembre.pdf
  photo_vacances.jpg    ->  dossier_test/jpg/photo_vacances.jpg
"""
from pathlib import Path
import shutil

folder = Path(__file__).parent / "dossier_test"
number = 0
for file in folder.iterdir():
    if file.is_file():
        extension = file.suffix[1:].lower()
        match extension:
            case 'pdf' | 'docx' | 'txt':
                category = "Documents"
            case 'jpg' | 'jpeg' | 'png':
                category = "Photos"
            case 'xls' | 'xlsx' | 'csv':
                category = "Tableurs"
            case _:
                category = "Autres"
        sub_folder = folder / category
        sub_folder.mkdir(exist_ok=True)
        shutil.move(file, sub_folder)
        number += 1
print(f"{number} fichiers rangés avec succès")
