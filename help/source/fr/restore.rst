Restaurer une sauvegarde
========================

Une sauvegarde est un projet QGIS normal : on l'ouvre comme n'importe quel projet.

#. Dans QGIS, :menuselection:`Projet --> Ouvrir…`.
#. Choisissez la sauvegarde : ``Site_A_backup.qgz`` à côté du projet, ou la copie
   datée voulue dans le dossier de sauvegarde (la plus récente a la date la plus grande).
#. Vérifiez le projet, puis :menuselection:`Projet --> Enregistrer sous…` à la place
   du projet d'origine (ou sous un nouveau nom).

.. tip::

   Ne travaillez pas directement dans la copie de sauvegarde : elle pourrait être
   supprimée par la limite du nombre de copies. Enregistrez-la d'abord sous un autre nom.

Couches introuvables
--------------------

Si le projet utilise des **chemins relatifs** (réglage par défaut de QGIS), les chemins
d'une copie datée sont relatifs au **dossier de sauvegarde**. Si vous ouvrez la copie
depuis ce dossier, QGIS retrouve normalement les couches ; après l'avoir enregistrée à
la place du projet d'origine, les chemins sont recalculés.

Si QGIS signale des couches introuvables, utilisez la fenêtre
:guilabel:`Gérer les couches non disponibles` pour pointer le bon dossier, ou réglez le
projet en chemins absolus (propriétés du projet, :guilabel:`Général`).
