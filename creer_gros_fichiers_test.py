"""
Prépare une fausse arborescence pour l'exercice 3.
Lance-le une fois : il crée un dossier "gros_fichiers_test" à côté de ce script,
avec des sous-dossiers et des fichiers de tailles variées.
Tu peux le relancer pour repartir de zéro (il efface et recrée le dossier).

Pour ne pas remplir ton disque, les tailles sont en Ko (kilo-octets) et pas
en Mo : l'exercice cherche donc les fichiers de plus de 100 Ko.
Le principe est exactement le même que pour 100 Mo.
"""

from pathlib import Path
import shutil

KO = 1024  # 1 Ko = 1024 octets

# chemin du fichier (relatif au dossier de test) : taille en Ko
FICHIERS = {
    "rapport_annuel.pdf": 340,
    "notes.txt": 2,
    "Documents/contrat_signe.pdf": 85,
    "Documents/manuel_utilisateur.pdf": 150,
    "Documents/Archives/vieux_budget.xlsx": 12,
    "Photos/2025/vacances_001.jpg": 210,
    "Photos/2025/vacances_002.jpg": 95,
    "Photos/2025/ete/panorama.jpg": 480,
    "Videos/onboarding.mp4": 900,
    "Logs/serveur.log": 100,              # exactement 100 Ko (piège !)
    "Logs/2024/serveur_ancien.log": 620,
    "Projets/ancien/sauvegarde/backup.zip": 1200,  # très profond (piège !)
    "Projets/script.py": 4,
    ".cache_navigateur": 300,             # fichier caché (piège !)
}

DOSSIERS_VIDES = ["Telechargements", "Photos/2026"]  # dossiers vides (piège !)

dossier = Path(__file__).parent / "gros_fichiers_test"

if dossier.exists():
    shutil.rmtree(dossier)
dossier.mkdir()

for chemin, taille_ko in FICHIERS.items():
    fichier = dossier / chemin
    fichier.parent.mkdir(parents=True, exist_ok=True)
    fichier.write_bytes(b"0" * taille_ko * KO)

for chemin in DOSSIERS_VIDES:
    (dossier / chemin).mkdir(parents=True, exist_ok=True)

print(f"{len(FICHIERS)} fichiers créés dans : {dossier}")
