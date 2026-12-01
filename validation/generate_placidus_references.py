import swisseph as swe
import json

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

    references = generate_references()

    with open("tests/fixtures/placidus_reference.json", "w", encoding="utf-8") as file:
        json.dump(references, file, indent=4)

save_references()


# with open("tests/fixtures/placidus_reference.json", "r", encoding="utf-8") as file:
    # references = json.load(file)
    # print(type(references))
    # print(len(references))
    # print(references[0])