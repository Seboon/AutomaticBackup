La fenêtre de réglages
======================

La fenêtre s'ouvre avec le bouton de la barre d'outils **Sauvegarde automatique** ou par
:menuselection:`Extensions --> Sauvegarde automatique`. Elle affiche les réglages
**du projet en cours** ; :guilabel:`OK` les enregistre et les applique aussitôt,
:guilabel:`Annuler` ferme la fenêtre sans rien changer.

.. image:: ../_static/img/dialog_fr.png
   :alt: Fenêtre de Sauvegarde automatique
   :width: 560px

Activer la sauvegarde automatique pour ce projet
   Lance les sauvegardes du projet. Décochez la case puis :guilabel:`OK` pour les arrêter.

Intervalle
   Temps entre deux sauvegardes, de 1 à 60 minutes. Le décompte repart quand vous
   validez la fenêtre ou ouvrez le projet. Aucune copie n'est faite si le projet
   n'a pas été modifié depuis.

Enregistrer les couches en édition avant chaque sauvegarde
   Enregistre aussi les modifications des couches vecteur en cours d'édition.
   Lisez :doc:`layer_editing` avant de l'activer.

Sauvegarder aussi à la fermeture du projet
   Quand le projet est fermé (nouveau projet, ouverture d'un autre projet, fermeture de
   QGIS) et qu'il a été modifié depuis la dernière sauvegarde, une dernière copie est
   écrite. Même si vous répondez « Ne pas enregistrer », cette dernière version reste
   ainsi récupérable. Les couches en édition ne sont **pas** enregistrées à ce moment-là.
   Cochée par défaut.

Conserver des copies datées dans un dossier
   Sans cette option, un seul fichier ``<projet>_backup`` est remplacé à côté du
   projet. Avec, chaque sauvegarde crée une nouvelle copie datée dans le dossier
   choisi (voir :doc:`backup_files`) :

   * :guilabel:`Dossier` : dossier existant où écrire les copies ;
   * :guilabel:`Nombre maximal de copies` : au-delà, les plus anciennes sont supprimées ;
   * :guilabel:`Supprimer les copies de plus de` : âge maximal en jours,
     ``jamais`` (0) pour ne pas limiter l'âge. Voir :doc:`retention`.

Ligne d'information
   Sous les options, la fenêtre indique le nom du fichier qui sera écrit.

:guilabel:`Sauvegarder maintenant`
   Enregistre les réglages et écrit tout de suite une copie du projet, même s'il n'a pas
   été modifié et même si la sauvegarde automatique n'est pas activée : pratique avant une
   opération risquée.

Page À propos
-------------

L'onglet :guilabel:`À propos`, à gauche de la fenêtre, donne le lien vers cette
documentation (dans la langue de QGIS), la version du plugin et les coordonnées de
l'auteur. La documentation s'ouvre aussi depuis le menu
:menuselection:`Aide --> Extensions --> Automatic Backup` de QGIS.

.. image:: ../_static/img/dialog_about_fr.png
   :alt: Page À propos
   :width: 560px

Bouton de la barre d'outils
---------------------------

L'icône indique l'état du projet en cours :

* |on| en couleur : la sauvegarde automatique est active ; l'info-bulle donne l'intervalle ;
* |off| en gris : elle est désactivée pour ce projet (ou le projet n'est pas enregistré).

.. |on| image:: ../_static/img/plugin_icon.svg
   :width: 20px

.. |off| image:: ../_static/img/plugin_icon_off.svg
   :width: 20px

Projet non enregistré
---------------------

Un projet qui n'a jamais été enregistré n'a pas de fichier : la fenêtre le signale et
les réglages sont désactivés. Enregistrez le projet puis rouvrez la fenêtre.

.. image:: ../_static/img/dialog_unsaved_fr.png
   :alt: Fenêtre pour un projet non enregistré
   :width: 560px
