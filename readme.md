# 🪐 ASTRO-LOGIK

![Python](https://img.shields.io/badge/Python-3.14-3776AB?logo=python&logoColor=white)
![NASA](https://img.shields.io/badge/API-NASA%20Horizons-0B3D91)
![Pytest](https://img.shields.io/badge/Testing-Pytest-0A9EDC?logo=pytest)
![CLI](https://img.shields.io/badge/Interface-CLI-purple)
![Status](https://img.shields.io/badge/Status-In%20development-yellow)
![Matplotlib](https://img.shields.io/badge/Graphics-Matplotlib-11557C)
![Tests](https://img.shields.io/badge/Tests-635%20passed-brightgreen)

<p align="center"><strong>Des calculs astronomiques irréprochables au service d'interprétations parfaitement invérifiables.</strong></p>
<p align="center">
  <img src="pictures/kermit astrology.jpg" width="350" alt="Illustration readme">
</p>

**ASTRO-LOGIK** est un projet Python de calcul et de représentation graphique de thèmes astrologiques utilisant de véritables données astronomiques fournies par la NASA.

L'objectif est de développer progressivement une application capable de calculer les positions planétaires, les angles du thème natal et les maisons astrologiques dans différents systèmes de domification, puis de générer une représentation graphique personnalisable du thème astral.

> 🔧 **Statut : en développement**
> - Interface en ligne de commande (CLI) et visualisation graphique avec Matplotlib.
> - Quatre systèmes de domification implémentés : maisons égales, Porphyre, Placidus et signes entiers.
> - Calcul des cuspides de Placidus validé numériquement par comparaison avec Swiss Ephemeris sur les configurations étudiées.
> - Moteur de rendu graphique personnalisable avec résolution des collisions angulaires entre glyphes planétaires.
> - 635 tests automatisés réussis, dont 307 consacrés au moteur graphique et 16 tests d'intégration répartis entre le moteur de calcul et le moteur de rendu.
> - Version actuelle : v0.2.0 intégrant la représentation graphique du thème astral et l'export vectoriel SVG.
> - [Télécharger les versions disponibles](https://github.com/Aliss-13/astrologik/releases).

## ✨ Fonctionnalités actuelles

### 🌍 Données astronomiques

- Récupération des longitudes écliptiques géocentriques via l'API NASA JPL Horizons.
- Calcul des signes du zodiaque occidental tropical et des positions en degrés dans chaque signe.
- Affichage des positions de dix corps célestes : Soleil, Lune, Mercure, Vénus, Mars, Jupiter, Saturne, Uranus, Neptune et Pluton.
- Géocodage des lieux via l'API Nominatim (OpenStreetMap).

### 🕒 Dates et calculs temporels

- Validation et normalisation des dates et heures saisies.
- Gestion des saisies invalides et possibilité d'annuler la saisie.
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

### 🎨 Représentation graphique du thème astral

- Génération d'une carte astrale en projection polaire avec Matplotlib.
- Orientation automatique de la carte selon la position de l'ascendant, lorsqu'il est défini.
- Représentation des douze signes du zodiaque, des graduations angulaires et des maisons astrologiques.
- Affichage des quatre angles principaux, des glyphes planétaires et des aspects.
- Conservation d'une représentation graphique partielle lorsque l'ascendant ou les maisons ne peuvent pas être déterminés.
- Export de la carte astrale au format vectoriel SVG avec un nom de fichier horodaté en UTC.
- Génération de deux fichiers SVG distincts lorsque les deux occurrences d'une heure ambiguë sont calculées.
- Séparation de la création de la figure, de son export et de son affichage.

#### Résolution des collisions angulaires

- Développement d'un solveur itératif indépendant dans `numerical/solvers.py`.
- Répartition des glyphes planétaires selon une séparation angulaire minimale configurable.
- Gestion de la circularité des longitudes et du franchissement de 0°.
- Traitement des positions identiques ou très rapprochées.
- Conservation des longitudes astronomiques réelles, indépendamment du déplacement graphique des glyphes.
- Tracé de repères reliant les positions réelles des planètes à leurs positions d'affichage.
- Contrôle de la faisabilité géométrique et gestion des échecs de convergence.

#### Personnalisation graphique

La configuration du rendu est centralisée dans la dataclass `ChartStyle` :

- Dimensions de la figure et rayons des différents cercles.
- Épaisseurs et couleurs des tracés.
- Palettes de couleurs des planètes et des aspects.
- Tailles des polices et arrière-plans des glyphes.
- Calcul automatique des rayons intermédiaires et des longueurs des graduations.
- Protection des attributs et des palettes contre les modifications accidentelles.
- Validation des paramètres et de leur cohérence géométrique dès l'instanciation.

Le moteur graphique est organisé en modules distincts pour la configuration, les calculs géométriques, les fonctions de dessin et l'assemblage de la figure.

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

<p align="center">
<img src="pictures/astroprov.png" alt="Capture d'écran d'ASTROLOGIK" width="950"></p>
<p align="center">
<img src="pictures/carte astrale normale.png" alt="Carte astrale" width="550"></p>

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
- **Matplotlib** : génération de cartes astrales en projection polaire et export vectoriel SVG.
- **NumPy** : génération de séquences numériques pour les tracés graphiques.
- **types.MappingProxyType** : protection des palettes de couleurs contre les modifications.
- **matplotlib.colors** : validation des couleurs de la configuration graphique.
- **xml.etree.ElementTree** : analyse de la structure XML des fichiers SVG générés.
- **PyInstaller** : génération d'un exécutable Windows autonome et gestion des dépendances nécessaires à sa distribution.

## 📁 Architecture du projet

```text
ASTROLOGIK/
│
├── api/
│   ├── astronomy.py                  # API NASA JPL Horizons : positions astronomiques
│   └── geography.py                  # API Nominatim : géocodage
│
├── astrology/
│   ├── zodiac.py                     # Conversion des longitudes en signes tropicaux
│   ├── geometry.py                   # Géométrie du cercle zodiacal
│   ├── aspects.py                    # Identification des aspects planétaires
│   ├── houses.py                     # Domification et attribution des maisons
│   └── calculate_natal_chart.py      # Calcul et assemblage du thème natal
│
├── astronomy/
│   ├── coordinates.py                # Angles, coordonnées équatoriales, semi-arcs
│   └── time_calculations.py          # Jours juliens, obliquité et calculs sidéraux
│
├── numerical/
│   └── solvers.py                    # Dichotomie et résolution des collisions angulaires
│
├── debug/
│   ├── debug_ascendant.py            # Diagnostic géométrique de l'ascendant
│   ├── debug_chart_collisions.py
│   └── debug_north_pole_chart.py
│
├── graphics/
│   ├── __init__.py
│   ├── style.py                      # Configuration graphique et validation des paramètres
│   ├── geometry.py                   # Calculs géométriques du rendu polaire
│   ├── drawing.py                    # Fonctions de dessin des éléments graphiques
│   └── create_natal_chart_figure.py  # Assemblage de la carte astrale
│
├── tests/                            # Tests automatisés
│   │
│   ├── astrology/
│   │   ├── aspects/
│   │   ├── geometry/
│   │   ├── houses/
│   │   └── zodiac/
│   │
│   ├── astronomy/
│   │   ├── coordinates/
│   │   └── time_calculations/
│   │
│   ├── dates_and_time/
│   │
│   ├── display/
│   │
│   ├── fixtures/
│   │   └── placidus_reference.json
│   │
│   ├── graphics/
│   │   ├── drawing/
│   │   ├── test_chart_style.py
│   │   └── test_graphics_geometry.py
│   │
│   ├── integration/
│   │   ├── test_calculate_natal_chart.py
│   │   └── test_create_natal_chart_figure.py
│   │
│   ├── numerical/
│   │
│   ├── user_input/
│   │
│   └── conftest.py                   # Configuration générale des tests
│
├── validation/                       # Procédure de validation externe
│   ├── swiss_ephemeris_validation.py
│   ├── test_swiss_ephemeris_validation.py
│   ├── generate_placidus_references.py
│   └── readme.md
│
├── pictures/                         # Illustrations et captures d'écran
│
├── dates_and_time.py                 # Fuseaux horaires et conversions UTC
├── display.py                        # Affichage et couleurs du terminal
├── main.py                           # Orchestration, export et affichage du thème natal
├── models.py                         # Dataclasses du thème natal
├── requirements.txt                  # Dépendances d'exécution
├── requirements-dev.txt              # Dépendances de développement et de tests
├── user_input.py                     # Gestion des saisies utilisateur
├── build.md                          # Guide de compilation
└── pytest.ini                        # Configuration des imports et de la collecte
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

Pour générer un exécutable Windows à partir du code source, consulter le [guide de compilation](build.md).

Saisir une date au format `AAAA-MM-JJ HH:MM`, sélectionner un lieu et choisir un système de domification disponible.

Le fuseau horaire est déterminé automatiquement à partir des coordonnées géographiques du lieu sélectionné. Le programme prend également en charge les heures ambiguës ou inexistantes lors des changements d'heure.

Une fois le thème natal calculé, le programme affiche les résultats dans le terminal et ouvre une fenêtre contenant la carte astrale.
La figure est également exportée au format vectoriel SVG dans le répertoire de travail courant. Le nom du fichier contient la date et l'heure UTC du thème calculé. Exemple : `carte_astrale_1987-11-13_06h15_UTC.svg`.
Lorsque l'utilisateur choisit de calculer les deux occurrences d'une heure ambiguë, deux fichiers SVG distincts sont générés.
Un nouveau calcul portant sur le même instant UTC peut remplacer un fichier précédemment généré.

Une connexion Internet est nécessaire pour interroger JPL Horizons et Nominatim. Swiss Ephemeris n'est pas nécessaire pour utiliser le programme.

### 💻 Exécutable Windows

Un exécutable Windows autonome est proposé dans la section [Releases](https://github.com/Aliss-13/astrologik/releases) du dépôt.

Son utilisation ne nécessite ni installation de Python ni installation manuelle des dépendances.

Une connexion Internet et un répertoire de travail accessible en écriture sont nécessaires pour récupérer les données astronomiques et géographiques et enregistrer les cartes astrales au format SVG.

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

**635 tests réussis sur 635 (2 janvier 2027, Python 3.14.4, pytest 9.2.0).**

| Périmètre | Tests réussis |
|---|---:|
| Moteur de calcul et fonctionnalités existantes | 279 |
| Solveur de collisions angulaires | 49 |
| Configuration graphique (ChartStyle) | 218 |
| Géométrie graphique | 18 |
| Fonctions de dessin | 61 |
| Intégration du moteur graphique | 10 |
| **Total de la suite ordinaire** | **635** |
| Suite de validation externe (distincte) | 27 |

Pour les versions v0.1.1 et v0.2.0, l'installation des dépendances et l'exécution de la suite ordinaire ont été vérifiées dans un environnement virtuel vierge, ainsi que le fonctionnement de l'application avec les API réelles.

Pour la v0.2.0, la vérification des dépendances avec `pip check` n'a révélé aucun conflit.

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
- Le solveur de résolution des collisions angulaires : circularité, positions identiques, séparation minimale, faisabilité géométrique et échecs de convergence.

#### 🌐 Acquisition des données

- La récupération des positions planétaires via l'API NASA JPL Horizons.
- La gestion des données manquantes.

#### 🎨 Configuration graphique

218 tests automatisés vérifient la dataclass `ChartStyle` :

- Initialisation avec des paramètres par défaut ou personnalisés.
- Immutabilité des attributs et protection des palettes de couleurs.
- Indépendance des dictionnaires et copies défensives.
- Validation des rayons et de leur cohérence géométrique.
- Validation des dimensions, des épaisseurs, des couleurs et des tailles de police.
- Gestion des valeurs non finies et des valeurs limites.
- Calcul des rayons intermédiaires et des longueurs des graduations.
- Construction du dictionnaire de configuration des arrière-plans des glyphes.

#### 📐 Géométrie et dessin graphiques

79 tests automatisés vérifient les calculs géométriques et les fonctions de dessin :

- Calcul de l'orientation de la carte et des angles principaux.
- Génération des coordonnées angulaires des cercles.
- Configuration des axes polaires.
- Tracé des quatre angles principaux et des cercles concentriques.
- Représentation des signes zodiacaux et des graduations.
- Tracé des cuspides et numérotation des maisons.
- Représentation des aspects et des positions planétaires.
- Application des paramètres graphiques personnalisés.
- Gestion des éléments absents et des collisions planétaires.
- Continuité des raccordements lors du franchissement de 0°.

Les tests vérifient les propriétés et les coordonnées des objets Matplotlib, sans recourir à des comparaisons d'images pixel par pixel.

Le backend non interactif `Agg` est configuré pour l'ensemble de la suite de tests.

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

Dix tests d'intégration supplémentaires vérifient l'assemblage du thème astral graphique à partir de données simulées :

| Scénario | Vérification |
|---|---|
| Création de la figure | Type de l'objet retourné |
| Projection polaire | Présence d'un axe polaire unique |
| Orientation | Décalage angulaire du thème |
| Thème complet | Présence des éléments graphiques attendus |
| Absence de maisons | Conservation d'une représentation partielle |
| Absence d'ascendant | Orientation par défaut et représentation partielle |
| Collisions planétaires | Présence et positions d'affichage des glyphes |
| Dimensions personnalisées | Respect de la taille de la figure |
| Style personnalisé | Application des paramètres graphiques testés |
| Export SVG | Existence, taille non nulle et structure XML du fichier |

Ces tests utilisent des fixtures, des données synthétiques et des répertoires temporaires fournis par pytest. Les figures sont systématiquement fermées après leur utilisation dans les tests.

La vérification XML de l'export SVG porte sur la bonne formation du document et sur sa balise racine, sans constituer une validation exhaustive du standard SVG.

### 👁️ Validation manuelle du rendu graphique

Huit scénarios ont été vérifiés les 1er et 2 janvier 2027 :

| Scénario | Résultat |
|---|---|
| Paris — Placidus | Conforme |
| Paris — Maisons égales | Conforme |
| Paris — Porphyre | Conforme |
| Paris — Signes entiers | Conforme |
| Tromsø — Placidus | Rendu partiel conforme |
| Pôle Nord — Latitude 90° | Rendu partiel conforme |
| Collision de dix planètes à une longitude identique | Glyphes distincts et lisibles |
| Heure ambiguë — Double calcul | Deux cartes et deux fichiers SVG distincts |

Ces vérifications complètent les tests automatisés en contrôlant la cohérence visuelle et la lisibilité des cartes générées.

Aucune anomalie graphique bloquante n'a été identifiée sur les scénarios étudiés.

### 📦 Validation de l'exécutable Windows

L'exécutable de la v0.2.0 a été généré avec Python 3.14.4 et PyInstaller 6.22.3 dans un environnement virtuel dédié.

Les vérifications manuelles réalisées le 2 janvier 2027 portent sur :

- Le lancement de l'exécutable depuis PowerShell.
- La récupération des données via les API réelles.
- Le calcul et l'affichage du thème natal dans le terminal.
- La génération du fichier SVG.
- L'ouverture et l'affichage de la carte astrale.
- Le fonctionnement de l'exécutable seul dans un répertoire indépendant du projet.

Le backend SVG de Matplotlib est explicitement inclus lors de la compilation afin de prendre en charge son chargement dynamique.

La procédure de compilation est documentée dans le [guide de compilation](build.md).

Ces vérifications ont été réalisées sur la machine de développement sous Windows.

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

La collecte par défaut depuis la racine se limite ainsi à `tests/`, tandis que `validation/` peut être sélectionné explicitement. Les 26 tests sur références JSON sont déjà inclus dans les 635 tests ordinaires.

## 🔮 Évolutions envisagées

- [x] Structurer les données et séparer le calcul du thème natal de son affichage.
- [x] Ajouter les premiers tests d'intégration du moteur de calcul.
- [x] Publier une première release (v0.1.1).
- [x] Générer une représentation graphique du thème astral.
- [x] Développer un solveur de collisions angulaires.
- [x] Centraliser et personnaliser la configuration graphique.
- [x] Tester automatiquement la configuration graphique.
- [x] Tester les fonctions de géométrie et de dessin.
- [x] Ajouter les tests d'intégration du moteur graphique.
- [x] Valider manuellement les principaux scénarios de rendu.
- [x] Vérifier l'installation et le fonctionnement dans un environnement virtuel vierge.
- [x] Générer et valider un exécutable Windows intégrant le moteur graphique.
- [x] Documenter la procédure de compilation et de validation de l'exécutable.
- [ ] Publier la version v0.2.0.
- [ ] Constituer une base de connaissances astrologiques avec SQLite.
- [ ] Ajouter des interprétations astrologiques.
- [ ] Développer une interface graphique (GUI).
- [ ] Enregistrer et consulter les thèmes dans une base SQLite.
- [ ] Implémenter les calculs de transits planétaires.
- [ ] Générer des prévisions astrologiques mensuelles et annuelles.
- [ ] Explorer différents systèmes astrologiques.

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
- La conception d'algorithmes itératifs de résolution de contraintes angulaires.
- La représentation de données en coordonnées polaires avec Matplotlib.
- La manipulation de séquences numériques avec NumPy.
- La création et l'export de figures vectorielles au format SVG.
- La conception de configurations immuables et personnalisables.
- La protection des collections avec MappingProxyType et les copies défensives.
- Les propriétés calculées avec @property.
- La validation des contraintes métier dès l'instanciation d'un objet.
- Les paramétrisations multiples et croisées avec pytest.
- La séparation des responsabilités entre configuration, géométrie, dessin et assemblage d'une figure.
- La manipulation des tableaux multidimensionnels NumPy et de leurs propriétés.
- L'inspection et la vérification des objets graphiques Matplotlib.
- La gestion du cycle de vie des ressources avec les fixtures `yield` et les blocs `try/finally`.
- L'utilisation de répertoires temporaires dans les tests automatisés.
- L'analyse de documents XML et la compréhension des espaces de noms.
- La validation structurelle des fichiers SVG générés.
- La distribution d'une application Python sous forme d'exécutable autonome avec PyInstaller.
- La compréhension des imports dynamiques et la gestion des dépendances non détectées automatiquement lors de la compilation.
- La validation fonctionnelle d'un exécutable indépendamment de l'environnement de développement.
- La documentation d'une procédure de compilation et de distribution logicielle.

---

*ASTRO-LOGIK : quand l'astronomie rencontre l'astrologie, sous la surveillance inquiète de Python.* 🪐
