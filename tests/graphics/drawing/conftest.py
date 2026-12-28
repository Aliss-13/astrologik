import matplotlib

matplotlib.use("Agg")

# Backend Agg ----------------------------------- Exécuter Matplotlib sans interface graphique
# Dans Matplotlib, le backend est la partie chargée notamment de transformer nos objets graphiques en un rendu exploitable.
#
# Notre code Python         Figure, Axes, lignes, textes...
# Backend interactif        TkAgg, QtAgg...                     Fenêtre graphique et interactions utilisateur
# Backend Agg               Non interactif                      Rendu en mémoire et export d'images matricielles

# Pour nos tests automatisés, nous n'avons pas besoin de fenêtre graphique.
# Nous allons donc sélectionner explicitement le backend Agg.

# Il est préférable de sélectionner le backend avant d'importer pyplot et avant de créer des figures.
# Plus tard, nous pourrons centraliser cette configuration pour l'ensemble de nos tests graphiques.

import matplotlib.pyplot as plt

import pytest

# Avant de commencer nos assertions, nous allons étudier cinq concepts.

# Backend Agg	                    Exécuter Matplotlib sans interface graphique
# Artist	                        Comprendre les objets qui composent un dessin
# Méthodes get_*()	                Récupérer les propriétés des objets graphiques
# Fixture avec yield	            Préparer et nettoyer notre environnement de test
# Comparaison des couleurs RGBA	    Vérifier les couleurs indépendamment de leur représentation


# Artist ----------------------------------- Comprendre les objets qui composent un dessin
# Une ArtistList n'est pas exactement une liste Python classique, mais nous pouvons notamment :
# - connaître sa longueur avec len() ;
# - accéder à un élément par son indice ;
# - parcourir ses éléments avec une boucle for.

# À retenir : dans notre projection polaire, chaque couple de coordonnées correspond à (θ, r), avec l'angle exprimé en radians.

# ax.plot([0, 1], [0.5, 0.5])
# <Axes.ArtistList of 1 lines>
# 1 objet Line2D reliant les points (0, 0.5) et (1, 0.5)

# Expression	    Nature	        Rôle
# ax.plot	        Méthode	        Dessiner des lignes
# ax.lines	        ArtistList	    Contenir les lignes dessinées
# ax.lines[0]	    Line2D	        Représenter la première ligne

# ax.text(0, 0.8, "♏")
# <Axes.ArtistList of 1 texts>
# 1 objet Text placé aux coordonnées (0, 0.8)

# ax.scatter([0, 1, 2], [0.3, 0.4, 0.5])
# <Axes.ArtistList of 1 collections>
# 1 objet PathCollection regroupant 3 points :
# (0, 0.3), (1, 0.4), (2, 0.5)


# Préparation : fig, ax = plt.subplots(...)
# Exécution du test : La fixture fournit ax au test.test_zodiacal_separation(ax)
# Nettoyage : plt.close(fig)


@pytest.fixture
def ax():
    fig, ax = plt.subplots(subplot_kw={"projection": "polar"})  # 1. Création de fig et ax.
    yield ax                                                    # 2. yield ax fournit les axes et suspend la fixture.
                                                                # 3. Pytest exécute notre fonction de test.
                                                                # 4. La fixture reprend son exécution.
    plt.close(fig)                                              # 5. plt.close(fig) ferme la figure, même si une assertion du test a échoué.

# La présence du paramètre ax indique à Pytest que ton test a besoin de la fixture du même nom.
# Ce mécanisme s'appelle l'injection de dépendances (dependency injection).
# Et désormais, chaque fois que tu écriras une nouvelle fonction de test avec le paramètre ax,
# tu disposeras automatiquement d'axes polaires neufs.

# ------------------------------------------ yield
# Nous voilà donc confrontés à un petit problème.
# - Avant le return ax : nous fermerions la figure prématurément.
# - Après le return ax : l'instruction ne serait jamais exécutée.

# Dans une fixture Pytest, yield permet de fournir une valeur au test, puis de reprendre l'exécution de la fixture lorsque le test est terminé.

# Avec return
# def ax():
#   fig, ax = ...
#   return ax
#   plt.close(fig)
# Nettoyage inaccessible.

# Avec yield
# def ax():
#   fig, ax = ...
#   yield ax
#   plt.close(fig)
# Nettoyage après le test.

# Cycle de vie d'une fixture utilisant yield
# 1. Création de fig et ax.
# 2. yield ax fournit les axes et suspend la fixture.
# 3. Pytest exécute notre fonction de test.
# 4. La fixture reprend son exécution.
# 5. plt.close(fig) ferme la figure, même si une assertion du test a échoué.

# return	                                yield
# Fournit une valeur	                    Fournit une valeur
# Termine la fonction	                    Suspend son exécution
# Ne permet pas de reprendre la fonction	Permet de reprendre son exécution
# Adapté aux fixtures simples	            Particulièrement adapté aux fixtures nécessitant un nettoyage

# Par défaut, Pytest utilise une portée function pour les fixtures. Chaque test demandant ax bénéficiera donc de sa propre figure.

# ax.grid(True)   8 lignes angulaires visibles.
# ax.grid(False)  8 lignes angulaires invisibles.

# ax.grid(False)

# Quadrillage angulaire : ax.get_xgridlines()
# assert len(ax.get_xgridlines()) == 8
# for line in ax.get_xgridlines():
#   assert not line.get_visible()

# Expressions génératrices équivalentes
# assert all(not line.get_visible() for line in ax.get_xgridlines())
# assert not any(line.get_visible() for line in ax.get_xgridlines())

# all(expression for element in iterable)
# - expression : quelle expression vérifie qu'une ligne est invisible ?
# - element : quel nom avons-nous donné à chaque ligne ?
# - iterable : quelle méthode renvoie notre collection de lignes ?

# Quadrillage radial : ax.get_ygridlines()
# assert len(ax.get_ygridlines()) > 0
# for line in ax.get_ygridlines():
#   assert not line.get_visible()
# assert all(not line.get_visible() for line in ax.get_ygridlines())