import swisseph as swe
import json
from pathlib import Path

# python -m validation.generate_placidus_references

def generate_reference(armc, latitude, mean_obliquity):

    reference = {}

    cusps, ascmc = swe.houses_armc(armc, latitude, mean_obliquity, hsys=b'P', ascmc9=0.0)

    reference["armc"] = armc
    reference["latitude"] = latitude
    reference["mean_obliquity"] = mean_obliquity
    reference["cusps"] = cusps

    return reference


def generate_references():

    configurations = [
         # Variation de la latitude
        (120, 45, 23.44),
        (120, -45, 23.44),
        (120, 0, 23.44),
        (120, 65, 23.44),
        (120, -65, 23.44),

        # Variation de l'angle sidéral local
        (0, 45, 23.44),
        (45, 45, 23.44),
        (90, 45, 23.44),
        (180, 45, 23.44),
        (270, 45, 23.44),
        (315, 45, 23.44),
        (359.99, 45, 23.44),

        # Variation de l'obliquité
        (120, 45, 0.1),
        (120, 45, 10),
        (120, 45, 22),
        (120, 45, 24),
        (120, 45, 35),

        # Variation de plusieurs paramètres
        (15, -30, 23.44),
        (225, -45, 23.44),
        (359.99, -65, 23.44),
        (0.01, 65, 23.44),
        (135, 50, 35),
        (280, -50, 35),
        (75, 0, 0.1),
        (200, 66.5, 23.44),
        (310, -66.5, 23.44)
    ]

    references = []

    for armc, latitude, mean_obliquity in configurations:
        print(armc, latitude, mean_obliquity)
        reference = generate_reference(armc, latitude, mean_obliquity)
        references.append(reference)

    return references


def save_references():
    # Récupérer la racine du projet.
    # Construire le chemin du fichier JSON.
    # Générer les références astronomiques.
    # Créer le dossier de destination si nécessaire.
    # Ouvrir le fichier en écriture.
    # Enregistrer les références avec json.dump().

    project_root = Path(__file__).resolve().parent.parent
    reference_path = project_root / "tests" / "fixtures" / "placidus_reference.json"

    references = generate_references()

    reference_path.parent.mkdir(parents=True, exist_ok=True)
    # - reference_path désigne notre fichier JSON.
    # - .parent récupère le dossier fixtures.
    # - .mkdir() crée ce dossier.
    # - parents=True crée les éventuels dossiers intermédiaires manquants.
    # - exist_ok=True permet de relancer le générateur sans erreur si le dossier existe déjà.

    with open(reference_path, "w", encoding="utf-8") as file:
        json.dump(references, file, indent=4)

        
save_references()