# Validation numérique du système Placidus

## Objectif

Vérifier la précision de l'implémentation du système de domification Placidus d'ASTROLOGIK par comparaison avec un moteur de calcul astronomique externe : Swiss Ephemeris.

## Source des données de référence

| Paramètre | Valeur |
|---|---|
| Moteur de référence | Swiss Ephemeris |
| Version du moteur | 2.10.03 |
| Bibliothèque Python | pyswisseph 2.10.3.2 |
| Version de Python | 3.11.9 |
| Fonction utilisée | `swe.houses_armc()` |
| Système de domification | Placidus (`b'P'`) |
| Configurations distinctes | 26 |
| Cuspides de référence | 312 |
| Tolérance absolue | 10⁻⁶ degré |

## Organisation des fichiers

- `validation/swiss_ephemeris_validation.py` : comparaison directe des résultats des deux moteurs.
- `validation/test_swiss_ephemeris_validation.py` : tests de validation externe.
- `validation/generate_placidus_references.py` : génération des données de référence.
- `tests/fixtures/placidus_reference.json` : stockage des références numériques.
- `tests/test_placidus_reference.py` : tests de non-régression indépendants de Swiss Ephemeris.

## Installation de l'environnement de validation

Depuis la racine du projet, sous Windows :

```powershell
py -3.11 -m venv .venv_validation
.\.venv_validation\Scripts\Activate.ps1
python -m pip install pyswisseph==2.10.3.2 pytest==9.2.0
```

## Exécution des tests de validation externe

```powershell
python -m pytest validation/ -v
```

La suite comprend 27 tests couvrant différentes latitudes, valeurs d'ARMC, obliquités et combinaisons de ces paramètres.

## Génération des références JSON

```powershell
python -m validation.generate_placidus_references
```

Le script génère automatiquement le fichier `tests/fixtures/placidus_reference.json`.

Chaque référence contient :

- `armc` : angle sidéral local en degrés ;
- `latitude` : latitude géographique en degrés ;
- `mean_obliquity` : obliquité moyenne de l'écliptique en degrés ;
- `cusps` : douze longitudes écliptiques de référence en degrés.

Les valeurs sont conservées sans arrondi volontaire.

**Attention :** chaque exécution du générateur remplace intégralement le fichier JSON précédent.

## Tests de non-régression

Les références enregistrées permettent de tester ASTROLOGIK sans installer Swiss Ephemeris dans son environnement principal.

```powershell
deactivate
.\.venv\Scripts\Activate.ps1
python -m pytest tests/test_placidus_reference.py -v
```

La comparaison repose sur la distance angulaire minimale entre chaque cuspide calculée et sa référence, afin de tenir compte de la circularité des longitudes.

La tolérance absolue est fixée à 10⁻⁶ degré.

## Limites de la validation

Swiss Ephemeris renvoie une erreur pour la configuration `(120, 45, 0)`, correspondant à une obliquité nulle. La cause exacte de cette erreur n'a pas été déterminée.

Une obliquité de 0,1° est donc utilisée pour cette comparaison externe. Les configurations théoriques à obliquité nulle restent couvertes par les tests unitaires d'ASTROLOGIK.

Les résultats obtenus valident les configurations étudiées, sans constituer une preuve d'exactitude pour l'ensemble des configurations possibles.

## Résultats

Validation initiale du 1er décembre 2026 :

- 27 tests de comparaison directe réussis.
- 26 configurations distinctes.
- 312 cuspides de référence validées.
- 26 tests de non-régression réussis sous Python 3.14.4.

Suite de tests ordinaire du 2 décembre 2026 :

- 209 tests réussis.