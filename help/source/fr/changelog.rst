Historique des versions
=======================

1.3
---

* Onglet :guilabel:`À propos` dans la fenêtre (lien vers l'aide, version, auteur), à la place
  du bouton :guilabel:`Aide`.
* Aide du plugin aussi dans le menu :menuselection:`Aide --> Extensions` de QGIS.

1.2
---

* Compatible **QGIS 4** (Qt6), toujours compatible QGIS 3.22 et suivants.
* Réglages propres à chaque projet ; :guilabel:`Enregistrer sous…` les conserve.
* Les sauvegardes démarrent dès l'ouverture d'un projet configuré, sans ouvrir la fenêtre.
* Le projet reste marqué comme modifié après une sauvegarde : QGIS demande toujours
  de l'enregistrer en le fermant.
* Copies datées : limite d'âge, date et heure à la minute dans les noms, pas de copie si rien n'a changé.
* Couches en édition : toutes les couches modifiées du projet sont enregistrées et
  restent en mode édition.
* Projets enregistrés dans une base ou un GeoPackage signalés au lieu d'échouer.
* :guilabel:`Annuler` ne laisse plus de réglages non validés en service.
* Fenêtre refaite, qui affiche le nom du fichier de sauvegarde.
* Interface et documentation en français et en anglais, selon la langue de QGIS.
* Barre d'outils propre au plugin.
* Nouvelle icône SVG, grisée quand la sauvegarde est désactivée pour le projet ;
  l'info-bulle donne l'intervalle.
* Dernière copie à la fermeture du projet (option, cochée par défaut).
* Bouton :guilabel:`Sauvegarder maintenant`.

1.1
---

* Conversion Qt6 / QGIS 4 (merci à lapineige).

1.0
---

* Réglages conservés à la réouverture de QGIS.
