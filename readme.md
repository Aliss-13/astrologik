# 🪐 ASTRO-LOGIK

![Python](https://img.shields.io/badge/Python-3.14-3776AB?logo=python&logoColor=white)
![NASA](https://img.shields.io/badge/API-NASA%20Horizons-0B3D91)
![Pytest](https://img.shields.io/badge/Testing-Pytest-0A9EDC?logo=pytest)
![CLI](https://img.shields.io/badge/Interface-CLI-purple)
![Status](https://img.shields.io/badge/Status-In%20development-yellow)

<p align="center"><strong>Des calculs astronomiques irréprochables au service d'interprétations parfaitement invérifiables.</strong></p>
<p align="center">
  <img src="pictures/kermit astrology.jpg" width="350" alt="Illustration readme">
</p>

**ASTRO-LOGIK** est un projet Python de calcul astrologique utilisant de véritables données astronomiques fournies par la NASA.

L'objectif est de développer progressivement une application capable de calculer les positions planétaires, les angles du thème natal et les maisons astrologiques dans différents systèmes de domification.

> 🔧 **Statut : en développement**
> - Version expérimentale, interface en ligne de commande (CLI).
> - Quatre systèmes de domification implémentés : maisons égales, Porphyre, Placidus et signes entiers.
> - Calcul des cuspides de Placidus validé numériquement par comparaison avec Swiss Ephemeris sur les configurations étudiées.
> - Gestion des limitations de Placidus aux latitudes polaires et des singularités géométriques de l’ascendant.
> - Architecture structurée autour du thème natal et séparation des calculs et de l’affichage.
> - 274 tests automatisés réussis, dont six scénarios d’intégration.

## ✨ Fonctionnalités actuelles

### 🌍 Données astronomiques

- Récupération des longitudes écliptiques géocentriques via l'API NASA JPL Horizons.
- Calcul des signes du zodiaque occidental tropical et des positions en degrés dans chaque signe.
- Affichage des positions de dix corps célestes : Soleil, Lune, Mercure, Vénus, Mars, Jupiter, Saturne, Uranus, Neptune et Pluton.
- Géocodage des lieux via l'API Nominatim (OpenStreetMap).

### 🕒 Dates et calculs temporels

- Saisie et validation des dates et heures.
- Détermination du fuseau horaire à partir des coordonnées géographiques et conversion de l'heure locale en UTC.
- Détection et traitement des heures ambiguës ou inexistantes lors des changements d'heure.
- Calcul des fractions de journée et des jours juliens.
- Calcul du temps sidéral de Greenwich, du temps sidéral local et de l'angle sidéral local.

### 🔭 Calculs astronomiques et conversions de coordonnées

- Calcul de l'obliquité moyenne de l'écliptique.
- Calcul de l'ascension droite et de la déclinaison des points situés sur l'écliptique.
- Calcul des semi-arcs diurne et nocturne.
- Calcul et normalisation de l'angle horaire.
- Calcul de la hauteur d’un point céleste à partir de la latitude, de la déclinaison et de l’angle horaire.
- Gestion des conversions entre degrés et radians, des erreurs d'arrondi et des domaines de définition des fonctions trigonométriques.

### 📐 Géométrie astrologique

- Calcul des distances angulaires entre deux positions sur le cercle zodiacal.
- Identification des aspects planétaires selon leurs angles et les tolérances définies.
- Calcul de l'ascendant (ASC), du descendant (DSC), du Milieu du Ciel (MC) et du Fond du Ciel (IC).
- Sélection de l’intersection orientale de l’écliptique et de l’horizon à partir de l’angle horaire, notamment aux hautes latitudes.
- Détection des pôles géographiques, des plans confondus ou numériquement indiscernables et des intersections situées sur le méridien local.

### 🧭 Systèmes de domification

- Calcul des douze cuspides selon quatre systèmes de domification.
- Détermination de la maison occupée par chaque planète à partir de sa longitude écliptique.
- Gestion du franchissement de 0° sur le cercle zodiacal.
- Affichage des positions planétaires avec leur signe, leur degré zodiacal et leur maison lorsque celle-ci est calculée.
- Poursuite de l'affichage du thème natal lorsque le système de domification sélectionné ne permet pas de calculer les maisons.
- Contrôle des arcs de Porphyre : somme de 360° et rejet des arcs nuls ou quasi nuls (tolérance absolue de `1e-9` degré).
- Conservation des données disponibles lorsque l’ascendant et les maisons ne peuvent pas être déterminés.

### 🧱 Structuration du thème natal

- Modélisation des données avec les dataclasses `Location`, `ChartParameters` et `NatalChart`.
- Centralisation des calculs dans `calculate_natal_chart()`, indépendamment de l’affichage.
- Transmission des erreurs de calcul dans le résultat du thème natal pour permettre un affichage partiel.

### 🧮 Placidus : résolution numérique

Le système Placidus repose sur la division temporelle des arcs diurnes et nocturnes. ASTRO-LOGIK calcule ses cuspides sans recourir à une bibliothèque astrologique dans son moteur de calcul.

- Construction d'une fonction résiduelle générique à partir de l'angle horaire et du semi-arc diurne.
- Résolution numérique des cuspides VIII, IX, XI et XII par dichotomie.
- Déduction des cuspides opposées par symétrie à 180° et utilisation des quatre angles principaux.
- Développement d'un solveur de dichotomie indépendant et réutilisable dans `numerical/solvers.py`.
- Tolérance angulaire de `1e-6` degré sur la largeur de l'intervalle de recherche.
- Déroulement des intervalles franchissant 0° et normalisation des résultats.
- Gestion des racines exactes, des intervalles sans changement de signe, des valeurs non finies et des échecs de convergence.
- Limitation configurable du nombre d'itérations.
- Détection des latitudes polaires pour lesquelles le système classique n'est pas défini.

La dichotomie suppose une fonction continue sur l'intervalle de recherche et un encadrement approprié de la racine. 

Lorsque le système Placidus n'est pas défini à la latitude sélectionnée, le programme informe l'utilisateur et poursuit l'affichage des données astronomiques et astrologiques disponibles, sans calculer les maisons.

## 🔬 Validation numérique indépendante

Les douze cuspides calculées par ASTRO-LOGIK ont été comparées à celles de Swiss Ephemeris, obtenues avec `swe.houses_armc()` et le système Placidus (`b'P'`).

| Indicateur | Résultat |
| --- | --- |
| Moteur de référence | Swiss Ephemeris 2.10.03 |
| Bibliothèque de validation | pyswisseph 2.10.3.2 |
| Configurations distinctes | 26 |
| Cuspides de référence | 312 |
| Tolérance absolue de comparaison | 10⁻⁶ degré |
| Tests de comparaison directe | 27/27 réussis |
| Tests sur références JSON | 26/26 réussis |

Les configurations couvrent les variations de latitude, d'angle sidéral local (ARMC) et d'obliquité, ainsi que des combinaisons de ces paramètres dans les deux hémisphères.

La comparaison utilise la distance angulaire minimale pour tenir compte de la circularité des longitudes. Toutes les cuspides comparées respectent la tolérance définie sur les configurations étudiées.

Les références sont générées et conservées dans un fichier JSON, permettant des tests de non-régression sans dépendance à Swiss Ephemeris dans l'environnement principal. Les chemins sont construits avec `pathlib` indépendamment du répertoire de travail courant.

La validation externe dispose d'un environnement Python distinct. Les deux suites de tests sont séparées par la configuration de Pytest.

Cette validation porte sur les cuspides et les configurations étudiées ; elle ne constitue ni une preuve universelle d'exactitude du moteur ni une validation scientifique des interprétations astrologiques.

Voir la [documentation de validation](validation/readme.md) pour la provenance des références, les commandes de reproduction et les limites rencontrées.

### Validation complémentaire de l’ascendant

Deux configurations symétriques aux hautes latitudes ont également été comparées à Swiss Ephemeris 2.10.03 (`houses_ex`, système `b'E'`, option `FLG_NONUT`), pour le 1er janvier 2000 à 11 h UTC : Tromsø (69.6492°, 18.9553°) et son antipode (-69.6492°, -161.0447°). Les ascendants de référence sont respectivement 306.4916031322761° et 126.49160313227617°. Les descendants sont déduits par opposition à 180°. La tolérance de comparaison retenue pour ces deux cas est d’une seconde d’arc. Cette validation ne s’étend pas à toutes les configurations polaires.

## 📸 Aperçu du programme

<img src="pictures/astroprov.png" alt="Capture d'écran d'ASTROLOGIK" width="950">

## 🛠️ Technologies utilisées

- **Python** : développement de l'application.
- **Requests** : communication avec les API NASA JPL Horizons et Nominatim.
- **Nominatim (OpenStreetMap)** : géocodage des lieux.
- **dataclasses** : modélisation des paramètres et des résultats du thème natal.
- **datetime** : manipulation des dates et des heures.
- **zoneinfo / tzdata** : gestion des fuseaux horaires.
- **math** : trigonométrie, calculs astronomiques et précision numérique.
- **pathlib** : construction et manipulation des chemins de fichiers.
- **json** : sérialisation et conservation des références numériques.
- **venv** : isolation des environnements et des dépendances.
- **pytest** : tests automatisés et tests de non-régression.
- **Swiss Ephemeris / pyswisseph** : référence externe de validation uniquement.

## 📁 Architecture du projet

```text
ASTROLOGIK/
├── api/
│   ├── astronomy.py           # API NASA JPL Horizons : positions astronomiques
│   └── geography.py           # API Nominatim : géocodage
│
├── astrology/
│   ├── zodiac.py              # Conversion des longitudes en signes tropicaux
│   ├── geometry.py            # Géométrie du cercle zodiacal
│   ├── aspects.py             # Identification des aspects planétaires
│   ├── houses.py              # Domification et attribution des maisons
│   └── natal_chart.py         # Calcul et assemblage du thème natal
│
├── astronomy/
│   ├── coordinates.py         # Angles, coordonnées équatoriales, semi-arcs
│   └── time_calculations.py   # Jours juliens, obliquité et calculs sidéraux
│
├── numerical/
│   └── solvers.py             # Solveur générique de dichotomie
│
├── debug/
│   └── debug_ascendant.py     # Diagnostic géométrique de l’ascendant
│
├── tests/
│   ├── fixtures/
│   │   └── placidus_reference.json
│   ├── test_calculate_natal_chart.py
│   ├── test_placidus_reference.py
│   └── ...                    # Autres tests automatisés
│
├── validation/
│   ├── swiss_ephemeris_validation.py
│   ├── test_swiss_ephemeris_validation.py
│   ├── generate_placidus_references.py
│   └── README.md              # Procédure de validation externe
│
├── pictures/                  # Illustrations et captures d'écran
├── dates_and_time.py          # Fuseaux horaires et conversions UTC
├── display.py                 # Affichage et couleurs du terminal
├── main.py                    # Orchestration du programme
├── models.py                  # Dataclasses du thème natal
├── requirements.txt           # Dépendances d'exécution
├── requirements-dev.txt       # Dépendances de développement et de tests
├── user_input.py              # Gestion des saisies utilisateur
└── pytest.ini                 # Configuration des imports et de la collecte
```

## 🚀 Installation et utilisation

Cloner le dépôt et se placer dans le dossier du projet.

Créer et activer un environnement virtuel sous Windows (environnement principal testé avec Python 3.14.4) :

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Installer les dépendances :

```powershell
python -m pip install -r requirements.txt
```

Lancer le programme :

```powershell
python main.py
```

Saisir une date au format `AAAA-MM-JJ HH:MM`, sélectionner un lieu et choisir un système de domification disponible.

Le fuseau horaire est déterminé automatiquement à partir des coordonnées géographiques du lieu sélectionné. Le programme prend également en charge les heures ambiguës ou inexistantes lors des changements d'heure.

Une connexion Internet est nécessaire pour interroger JPL Horizons et Nominatim. Swiss Ephemeris n'est pas nécessaire pour utiliser le programme.

## 🧪 Tests automatisés

Le projet utilise `pytest` pour vérifier les calculs astronomiques, géométriques, temporels et numériques.

### Suite ordinaire

Depuis la racine du projet, dans l'environnement virtuel `.venv`, installer les dépendances de développement :

```powershell
python -m pip install -r requirements-dev.txt
```

Exécuter la suite de tests :

```powershell
python -m pytest -v
```

**274 tests réussis sur 274 (14 décembre 2026, Python 3.14.4).**

L'installation des dépendances et l'exécution de la suite ordinaire ont également été vérifiées dans un environnement virtuel vierge, ainsi que le fonctionnement de l'application avec les API réelles.


Les tests couvrent notamment :

#### 🕒 Dates et calculs temporels

- Les conversions entre heures locales et UTC, les transitions horaires et les fuseaux internationaux.
- Les fractions de journée, les jours juliens et les règles du calendrier grégorien.
- Les temps sidéraux de Greenwich et local, avec comparaison à des références externes.

#### 🔭 Astronomie et coordonnées

- L'obliquité moyenne de l'écliptique.
- L'ascension droite et la déclinaison.
- Les semi-arcs diurne et nocturne, l'angle horaire et la hauteur céleste.

#### 📐 Géométrie astrologique

- Les calculs zodiacaux et les distances angulaires.
- Le calcul et l'affichage des aspects planétaires.
- L'ascendant et le descendant, avec comparaison à des références externes, y compris aux hautes latitudes.
- Les singularités géométriques et les latitudes invalides.
- Le Milieu du Ciel et le Fond du Ciel.

#### 🧭 Domification

- Les quatre systèmes de domification : maisons égales, Porphyre, Placidus et signes entiers.
- La sélection et l'exécution des différents systèmes de domification.
- L'attribution des planètes aux maisons astrologiques.
- Le rejet des arcs invalides, nuls ou quasi nuls de Porphyre.
- Les découpages de Porphyre, des maisons égales et des signes entiers avec les angles de Tromsø.

#### 🧮 Résolution et validation numériques

- Le solveur générique de dichotomie.
- La fonction résiduelle de Placidus et la résolution numérique des cuspides.
- Le calcul des douze cuspides de Placidus et leur comparaison aux références JSON.
- Les cas limites numériques, les erreurs d'arrondi, les latitudes polaires et les échecs de convergence.

#### 🌐 Acquisition des données

- La récupération des positions planétaires via l'API NASA JPL Horizons.
- La gestion des données manquantes.

#### 🔗 Tests d’intégration

Six scénarios vérifient la chaîne de calcul du thème natal avec des positions planétaires simulées par des fixtures et `monkeypatch` :

| Lieu | Domification | Résultat attendu |
| --- | --- | --- |
| Paris | Placidus | Thème complet |
| Tromsø | Placidus | Thème partiel, erreur de domification |
| Pôle Nord | Placidus | Thème partiel, ascendant et maisons indéterminés |
| Tromsø | Maisons égales | Thème complet |
| Tromsø | Porphyre | Thème complet |
| Tromsø | Signes entiers | Thème complet |

Les tests vérifient les angles, les aspects attendus, les cuspides, les attributions planétaires et la gestion des erreurs, sans appel réel à NASA Horizons.

### Suite de validation externe

Dans un environnement `.venv_validation` utilisant Python 3.11.9 et les dépendances de validation :

```powershell
python -m pytest validation/ -v
```

**27 tests réussis sur 27 (2 décembre 2026).**

Les suites sont séparées grâce à `pytest.ini` :

```ini
[pytest]
pythonpath = .
testpaths = tests
```

La collecte par défaut depuis la racine se limite ainsi à `tests/`, tandis que `validation/` peut être sélectionné explicitement. Les 26 tests sur références JSON sont déjà inclus dans les 274 tests ordinaires.

## 🔮 Évolutions envisagées

- [x] Structurer les données et séparer le calcul du thème natal de son affichage.
- [x] Ajouter les premiers tests d’intégration du moteur de calcul.
- [ ] Préparer une première release.
- [ ] Renforcer les tests de l’interface et étendre la couverture des configurations géométriques.
- [ ] Générer une représentation graphique du thème astral.
- [ ] Explorer différents systèmes astrologiques.
- [ ] Ajouter des interprétations astrologiques.
- [ ] Implémenter les calculs de transits planétaires.
- [ ] Enregistrer et consulter les thèmes dans une base SQLite.

## 📚 Objectifs pédagogiques

Ce projet me permet d'approfondir :

- La consommation et l'intégration de plusieurs API REST et le traitement de leurs réponses.
- La séparation des responsabilités entre acquisition des données, calculs, saisies utilisateur et affichage.
- Le traitement de données astronomiques.
- La manipulation des dates et des fuseaux horaires.
- La trigonométrie sphérique et les conversions de coordonnées.
- Les méthodes numériques de recherche de racines, notamment la dichotomie.
- La précision des nombres flottants, les tolérances et la gestion des cas limites.
- Les fonctions d'ordre supérieur et les fermetures (closures).
- L'organisation modulaire d'une application Python et la conception de fonctions indépendantes, réutilisables et testables.
- Les annotations de type et la documentation des fonctions.
- La modélisation des données avec les dataclasses.
- La manipulation des chemins et la sérialisation des données JSON.
- Les tests automatisés avec `pytest` : paramétrage, exceptions, fixtures, simulations avec `monkeypatch`, tests d’intégration et tests de non-régression.
- La validation numérique par comparaison à un moteur externe et la constitution de données de référence reproductibles.
- L'isolation des dépendances et la configuration de suites de tests distinctes.
- Le versionnement du code avec Git et GitHub.

---

*ASTRO-LOGIK : quand l'astronomie rencontre l'astrologie, sous la surveillance inquiète de Python.* 🪐
