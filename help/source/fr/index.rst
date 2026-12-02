Automatic Backup
================

*English version:* `documentation in English <../en/index.html>`_

**Automatic Backup** (*Sauvegarde automatique*) est un plugin QGIS qui enregistre
une copie du **fichier de projet** à intervalle régulier, sans toucher au projet
sur lequel vous travaillez.

.. figure:: ../_static/img/modes_fr.png
   :alt: Fichier unique ou copies datées
   :width: 100%

   Deux façons de sauvegarder : un seul fichier ``_backup`` à côté du projet,
   remplacé à chaque fois, ou un historique de copies datées dans un dossier.

Le plugin permet de :

* sauvegarder le projet toutes les 1 à 60 minutes, avec des réglages propres à chaque projet ;
* garder un seul fichier de secours ou un historique de copies datées ;
* limiter le nombre de copies et supprimer les plus anciennes ;
* enregistrer en même temps les couches en cours d'édition ;
* faire une dernière copie à la fermeture du projet, ou une copie à la demande ;
* reprendre les sauvegardes dès l'ouverture d'un projet configuré.

.. attention::

   Le plugin copie le **fichier de projet** (``.qgs``, ``.qgz``) : couches, styles,
   mises en page… mais **pas les données** des couches (GeoPackage, shapefiles,
   rasters, bases de données). Sauvegardez-les par ailleurs.

Par où commencer ?
------------------

* Première utilisation : :doc:`installation` puis :doc:`quickstart`.
* Le détail de chaque option : :doc:`interface`.
* Choisir entre fichier unique et copies datées : :doc:`backup_files` et :doc:`retention`.
* Récupérer un projet après un problème : :doc:`restore`.
* Une sauvegarde ne se fait pas : :doc:`faq`.

.. toctree::
   :caption: Prise en main
   :hidden:

   installation
   quickstart
   interface

.. toctree::
   :caption: Sauvegardes
   :hidden:

   backup_files
   retention
   layer_editing
   restore

.. toctree::
   :caption: Pour aller plus loin
   :hidden:

   behaviour

.. toctree::
   :caption: Aide
   :hidden:

   faq
   changelog
