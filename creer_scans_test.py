"""
Prépare un faux dossier de scans pour l'exercice 2.
Lance-le une fois : il crée un dossier "scans_test" à côté de ce script.
Tu peux le relancer pour repartir de zéro (il efface et recrée le dossier).
"""

from pathlib import Path
import shutil

FICHIERS = [
    "scan001.pdf",
    "scan002.pdf",
    "scan003.pdf",
    "scan004.pdf",
    "scan005.pdf",
    "scan006.pdf",
    "scan007.pdf",
    "scan008.pdf",
    "scan9.pdf",            # numéro sans les zéros devant (piège !)
    "scan10.pdf",           # idem (piège !)
    "Scan011.PDF",          # majuscules (piège !)
    "notes_scanner.txt",    # contient "scan" mais n'est PAS un scan (piège !)
    "procedure_scan.docx",  # idem (piège !)
]

dossier = Path(__file__).parent / "scans_test"

if dossier.exists():
    shutil.rmtree(dossier)
dossier.mkdir()

for nom in FICHIERS:
    (dossier / nom).touch()

print(f"{len(FICHIERS)} fichiers créés dans : {dossier}")
