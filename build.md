# Compilation d'ASTRO-LOGIK

## 1. Environnement de compilation

La compilation de l'exécutable Windows est réalisée dans un environnement virtuel dédié, indépendant de l'environnement de développement.

Versions utilisées pour la v0.2.0 :

- Python 3.14.4
- PyInstaller 6.22.3

## 2. Création de l'environnement virtuel

Depuis la racine du projet, dans PowerShell :

```powershell
py -3.14 -m venv .venv_build
```

## 3. Installation des dépendances

```powershell
.\.venv_build\Scripts\python.exe -m pip install -r requirements.txt
.\.venv_build\Scripts\python.exe -m pip install pyinstaller==6.22.3
```

Vérification de la cohérence des dépendances :

```powershell
.\.venv_build\Scripts\python.exe -m pip check
```

## 4. Génération de l'exécutable Windows

```powershell
.\.venv_build\Scripts\python.exe -m PyInstaller --clean --onefile --hidden-import=matplotlib.backends.backend_svg --name "ASTRO-LOGIK-v0.2.0-windows" main.py
```

### Options de compilation

| Option | Description |
|---|---|
| `--clean` | Nettoyage du cache et des fichiers temporaires de PyInstaller. |
| `--onefile` | Regroupement de l'application et de ses dépendances dans un seul exécutable. |
| `--hidden-import` | Inclusion explicite d'un module non détecté automatiquement. |
| `--name` | Définition du nom de l'exécutable. |

### Particularité du backend SVG de Matplotlib

Le module `matplotlib.backends.backend_svg` est chargé dynamiquement par Matplotlib lors de l'export SVG.

Son inclusion explicite est nécessaire pour éviter l'erreur suivante dans l'exécutable :

```text
ModuleNotFoundError: No module named 'matplotlib.backends.backend_svg'
```

## 5. Emplacement de l'exécutable

L'exécutable généré est disponible dans :

```text
dist/ASTRO-LOGIK-v0.2.0-windows.exe
```

Le numéro de version doit être adapté lors des prochaines releases.

## 6. Validation avant publication

- [ ] Lancer l'exécutable depuis PowerShell.
- [ ] Vérifier la recherche géographique.
- [ ] Vérifier la récupération des positions planétaires.
- [ ] Vérifier le calcul et l'affichage du thème natal dans le terminal.
- [ ] Vérifier la génération du fichier SVG.
- [ ] Vérifier l'ouverture et l'affichage de la carte astrale.
- [ ] Vérifier la fermeture normale du programme.
- [ ] Copier l'exécutable seul dans un dossier indépendant du projet et vérifier son fonctionnement.

L'application nécessite une connexion Internet pour interroger les services NASA Horizons et Nominatim.