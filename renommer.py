"""
Exercice 2 : renommer des fichiers en masse.

Objectif : renommer tous les scans PDF de "scans_test" au format
facture_2026-12_XXX.pdf, avec un numéro toujours sur 3 chiffres.
  scan001.pdf  ->  facture_2026-12_001.pdf
  scan9.pdf    ->  facture_2026-12_009.pdf
  Scan011.PDF  ->  facture_2026-12_011.pdf

Les autres fichiers (notes, procédures...) ne doivent PAS être touchés.
"""

from pathlib import Path
import datetime
import re

dossier = Path(__file__).parent / "scans_test"

date = datetime.date.today()
for fichier in dossier.iterdir():
    if fichier.is_file():
        #Là je vais extraire le chiffre de chaque nom de fichier
        chiffre = ""
        for ch in fichier.name:
            if ch.isdigit():
                chiffre += ch
        if fichier.suffix.lower() == ".pdf" and fichier.name.lower().startswith("scan"):
                nouveau_nom = f"facture_{date:%Y-%m}_{int(chiffre):03d}.pdf"
                fichier.rename(dossier / nouveau_nom)
