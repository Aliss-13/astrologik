# 🪐 ASTRO-LOGIK

<p align="center"><strong>Des calculs astronomiques irréprochables au service d'interprétations parfaitement invérifiables.</strong></p>
<p align="center">
  <img src="pictures/kermit astrology.jpg" width="350" alt="Illustration readme">
</p>

**ASTRO-LOGIK** est un projet Python de calcul astrologique utilisant de véritables données astronomiques fournies par la NASA.

L'objectif est de développer progressivement une application capable de calculer les positions planétaires, les angles du thème natal et les maisons astrologiques dans différents systèmes de domification.

> 🔧 **Statut : en développement**  
> Version expérimentale, interface en ligne de commande (CLI).  
> Système Placidus en cours d'implémentation.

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
- Gestion des conversions entre degrés et radians, des erreurs d'arrondi et des domaines de définition des fonctions trigonométriques.

### 📐 Géométrie astrologique

- Calcul des distances angulaires entre deux positions sur le cercle zodiacal.
- Identification des aspects planétaires selon leurs angles et les tolérances définies.
- Calcul de l'ascendant (ASC), du descendant (DSC), du Milieu du Ciel (MC) et du Fond du Ciel (IC).
- Calcul des cuspides selon les systèmes de maisons égales et de Porphyre.
- Détermination de la maison occupée par chaque planète à partir de sa longitude écliptique.
- Gestion du franchissement de 0° sur le cercle zodiacal.

### 🧭 Systèmes de domification

| Système | État |
| --- | --- |
| Maisons égales | Implémenté |
| Porphyre | Implémenté |
| Placidus | En développement : cuspide XI calculée et testée |
| Signes entiers | Prévu |

### 🧮 Placidus : résolution numérique (en développement)

Le système Placidus repose sur la division temporelle des arcs diurnes et nocturnes. Le projet implémente progressivement ses calculs sans recourir à une bibliothèque astrologique pour déterminer les cuspides.

- Construction d'une fonction résiduelle pour la cuspide XI à partir de l'angle horaire et du semi-arc diurne.
- Recherche de la racine par dichotomie avec une tolérance angulaire de `1e-6` degré sur la largeur de l'intervalle.
- Déroulement des intervalles franchissant 0° et normalisation des résultats.
- Gestion des racines exactes, des intervalles sans changement de signe et des échecs de convergence.
- Limitation configurable du nombre d'itérations.
- Détection des latitudes polaires pour lesquelles le système classique n'est pas défini.

La cuspide XI a fait l'objet de tests algorithmiques et d'un test de cohérence astronomique. Les autres cuspides et la comparaison indépendante avec des éphémérides de référence restent à réaliser.

## 📸 Aperçu du programme

<img src="pictures/astroprov.png" alt="Capture d'écran d'ASTROLOGIK" width="850">

## 🛠️ Technologies utilisées

- **Python** : développement de l'application.
- **Requests** : communication avec les API NASA JPL Horizons et Nominatim.
- **Nominatim (OpenStreetMap)** : géocodage des lieux.
- **datetime** : manipulation des dates et des heures.
- **zoneinfo / tzdata** : gestion des fuseaux horaires.
- **math** : trigonométrie, calculs astronomiques et précision numérique.
- **pytest** : tests unitaires automatisés.

## 📁 Architecture du projet

```text
ASTROLOGIK/
├── api/
│   ├── astronomy.py           # API NASA JPL Horizons : positions astronomiques
│   └── geography.py           # API Nominatim : géocodage
│
├── astrology/
│   ├── western.py             # Conversion des longitudes en signes tropicaux
│   ├── geometry.py            # Distances angulaires et formation des paires
│   ├── aspects.py             # Identification des aspects planétaires
│   └── houses.py              # Domification, attribution des maisons et Placidus
│
├── astronomy/
│   ├── coordinates.py         # Angles, coordonnées équatoriales, semi-arcs
│   └── time_calculations.py   # Jours juliens, obliquité et calculs sidéraux
│
├── tests/                     # Tests automatisés avec pytest
├── pictures/                  # Illustrations et captures d'écran
│
├── dates_and_time.py          # Fuseaux horaires et conversions UTC
├── display.py                 # Affichage et couleurs du terminal
├── main.py                    # Orchestration du programme
└── user_input.py              # Gestion des saisies utilisateur
```

## 🚀 Installation et utilisation

Cloner le dépôt et se placer dans le dossier du projet.

Créer et activer un environnement virtuel sous Windows :

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Installer les dépendances :

```powershell
python -m pip install requests tzdata pytest
```

Lancer le programme :

```powershell
python main.py
```

Saisir une date au format `AAAA-MM-JJ HH:MM`, sélectionner un lieu et choisir un système de domification disponible.

Le fuseau horaire est déterminé automatiquement à partir des coordonnées géographiques du lieu sélectionné. Le programme prend également en charge les heures ambiguës ou inexistantes lors des changements d'heure.

Une connexion Internet est nécessaire pour interroger JPL Horizons et Nominatim.

## 🧪 Tests unitaires

Le projet utilise `pytest` pour vérifier les calculs astronomiques, géométriques, temporels et numériques.

Lancer les tests :

```powershell
python -m pytest -v
```

**129 tests réussis sur 129 (28 novembre 2026).**

Les tests couvrent notamment :

- Les conversions entre heures locales et UTC, les transitions horaires et les fuseaux internationaux.
- Les calculs zodiacaux, les distances angulaires et les aspects planétaires.
- Les fractions de journée, les jours juliens et les règles du calendrier grégorien.
- Les temps sidéraux de Greenwich et local, avec comparaison à des références externes.
- L'obliquité moyenne de l'écliptique.
- L'ascendant et le descendant, avec comparaison à une référence externe.
- Le Milieu du Ciel et le Fond du Ciel.
- Les systèmes de maisons égales et de Porphyre.
- L'ascension droite, la déclinaison, les semi-arcs et l'angle horaire.
- La fonction résiduelle et la résolution numérique de la cuspide XI de Placidus.
- Les cas limites numériques, les erreurs d'arrondi, les latitudes polaires et les échecs de convergence.
- La récupération des positions planétaires et la gestion des données manquantes.

Les briques de calcul nécessaires à Placidus représentent à elles seules 49 tests réussis, dont 13 consacrés à la résolution de la cuspide XI.

## 🔮 Évolutions envisagées

- Finalisation du système Placidus et mutualisation de l'algorithme de dichotomie.
- Validation indépendante des cuspides de Placidus avec des éphémérides de référence.
- Implémentation du système des signes entiers.
- Génération d'un thème astral complet.
- Exploration de différents systèmes astrologiques.
- Interprétations astrologiques.
- Enregistrement et consultation des thèmes dans une base SQLite.

## 📚 Objectifs pédagogiques

Ce projet me permet d'approfondir :

- La consommation et l'intégration de plusieurs API REST et le traitement de leurs réponses.
- La séparation des responsabilités entre acquisition des données, calculs, saisies utilisateur et affichage.
- Le traitement de données astronomiques.
- La manipulation des dates et des fuseaux horaires.
- La trigonométrie sphérique et les conversions de coordonnées.
- Les méthodes numériques de recherche de racines, notamment la dichotomie.
- La précision des nombres flottants, les tolérances et la gestion des cas limites.
- L'organisation modulaire d'une application Python et la conception de fonctions indépendantes, réutilisables et testables.
- Les annotations de type et la documentation des fonctions.
- Les tests automatisés avec `pytest` : paramétrage, exceptions, simulations avec `monkeypatch` et tests de non-régression.
- Le versionnement du code avec Git et GitHub.

---

*ASTRO-LOGIK : quand l'astronomie rencontre l'astrologie, sous la surveillance inquiète de Python.* 🪐
