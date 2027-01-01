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