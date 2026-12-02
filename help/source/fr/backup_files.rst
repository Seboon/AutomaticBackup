.. _fr-backup-files:

Fichiers de sauvegarde
======================

.. figure:: ../_static/img/modes_fr.png
   :alt: Fichier unique ou copies datées
   :width: 100%

Fichier unique
--------------

Par défaut, le plugin écrit **un seul fichier**, à côté du projet, avec le suffixe
``_backup`` : pour ``Site_A.qgz``, la sauvegarde est ``Site_A_backup.qgz``.
Chaque nouvelle sauvegarde remplace la précédente.

C'est la solution la plus simple pour se protéger d'un plantage de QGIS. Mais si une
erreur passe inaperçue (une couche supprimée par mégarde, par exemple), elle sera
recopiée dans la sauvegarde suivante.

Copies datées
-------------

Avec :guilabel:`Conserver des copies datées dans un dossier`, chaque sauvegarde crée
un nouveau fichier dans le dossier choisi, nommé avec la date et l'heure :

``Site_A_backup_2026-12-02_10-40.qgz``

Si deux copies sont faites dans la même minute (avec :guilabel:`Sauvegarder maintenant`,
par exemple), la seconde reçoit le suffixe ``_1``.

Vous gardez ainsi un **historique** et pouvez revenir à l'état du projet d'il y a une
heure ou de la veille. Le nombre de copies et leur âge sont limités : voir
:doc:`retention`.

.. tip::

   Choisissez un dossier sur **un autre disque** que le projet (disque externe,
   serveur, dossier synchronisé) : les copies survivent alors à une panne du disque
   de travail.

Format
------

La sauvegarde a le même format que le projet : ``.qgz`` pour un projet ``.qgz``,
``.qgs`` pour un projet ``.qgs``. Chemins des couches, styles, mises en page, vues
cartographiques et propriétés du projet y sont enregistrés, comme dans un
enregistrement normal.

Quand une copie est-elle écrite ?
---------------------------------

À chaque échéance de l'intervalle, **si le projet a été modifié** (astérisque dans la
barre de titre de QGIS). Sinon, rien n'est écrit : pas de copie identique.

Deux autres moments, au choix :

* à la **fermeture du projet**, s'il a été modifié depuis la dernière copie (option
  :guilabel:`Sauvegarder aussi à la fermeture du projet`) ;
* **à la demande**, avec le bouton :guilabel:`Sauvegarder maintenant`.

Le fichier est d'abord écrit sous un nom temporaire dans le dossier de destination,
puis renommé : une sauvegarde interrompue ne laisse jamais de fichier à moitié écrit
à la place de la précédente.
