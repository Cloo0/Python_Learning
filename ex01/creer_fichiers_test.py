"""
Prépare un faux dossier "Téléchargements" pour l'exercice 1.
Lance-le une fois : il crée un dossier "dossier_test" à côté de ce script,
rempli de fichiers vides avec différentes extensions.
Tu peux le relancer pour repartir de zéro (il efface et recrée le dossier).
"""

from pathlib import Path
import shutil

FICHIERS = [
    "facture_novembre.pdf",
    "contrat_signe.PDF",          # extension en majuscules (piège !)
    "photo_vacances.jpg",
    "capture_ecran.png",
    "logo_entreprise.png",
    "inventaire_parc.xlsx",
    "budget_2026.xlsx",
    "liste_salaries.csv",
    "notes_reunion.txt",
    "presentation_onboarding.pptx",
    "installateur_vpn.dmg",
    "archive_logs.zip",
    "script_sauvegarde.py",
    "README",                     # pas d'extension (piège !)
    "rapport.final.docx",         # plusieurs points dans le nom (piège !)
]

dossier = Path(__file__).parent / "dossier_test"

if dossier.exists():
    shutil.rmtree(dossier)
dossier.mkdir()

for nom in FICHIERS:
    (dossier / nom).touch()

print(f"{len(FICHIERS)} fichiers créés dans : {dossier}")
