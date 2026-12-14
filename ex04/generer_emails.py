"""
Générer une adresse email pour chaque salarié.

Lit "salaries.csv" (colonnes : nom, prenom, service) et crée
"salaries_avec_emails.csv" avec une colonne "email" en plus.

Format attendu : prenom.nom@entreprise.com
  - tout en minuscules
  - sans accents          (Hélène Dubois    -> helene.dubois@entreprise.com)
  - sans espaces           (De La Fontaine   -> camille.delafontaine@entreprise.com)
  - sans apostrophes       (N'Diaye          -> awa.ndiaye@entreprise.com)
  - les tirets sont gardés (Jean-Baptiste    -> jean-baptiste.roux@entreprise.com)

Le fichier salaries.csv n'est jamais modifié : on écrit dans un nouveau fichier.
"""

from pathlib import Path
import csv
import unicodedata

folder = Path(__file__).parent
input_file = folder / "salaries.csv"
output_file = folder / "salaries_avec_emails.csv"
DOMAIN = "entreprise.com"


def clean(text):
    text = text.replace(" ", "").lower()
    text = text.replace("'", "")
    text = unicodedata.normalize("NFD", text)
    text = text.encode("ascii", "ignore").decode()
    return text


def create_username(first_name, last_name):
    first_name = clean(first_name)
    last_name = clean(last_name)
    username = f"{first_name}.{last_name}"
    return username


def create_csv(source, destination):
    with open(source, newline='', encoding="utf-8") as f_in:
        reader = csv.DictReader(f_in)
        with open(destination, 'w', newline='', encoding="utf-8") as f_out:
            writer = csv.DictWriter(
                f_out,
                fieldnames=["prenom", "nom", "service", "email"],
            )
            writer.writeheader()
            taken_usernames = set()
            created = 0
            for row in reader:
                username = create_username(row["prenom"], row["nom"])
                base_username = username
                index = 2
                while username in taken_usernames:
                    username = f"{base_username}{index}"
                    index += 1
                taken_usernames.add(username)
                row["email"] = f"{username}@{DOMAIN}"
                writer.writerow(row)
                created += 1
    print(f"{created} emails créés avec succès.")
    return destination


create_csv(input_file, output_file)

# TODO 5 : ouvrir salaries.csv et lire chaque ligne avec csv.DictReader

# TODO 6 : construire l'email avec clean() sur le prénom et le nom

# TODO 7 : écrire toutes les lignes (avec la colonne email) dans
#          salaries_avec_emails.csv avec csv.DictWriter

# TODO 8 : afficher le nombre d'emails générés
