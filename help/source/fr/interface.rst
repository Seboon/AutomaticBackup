La fenêtre de réglages
======================

La fenêtre s'ouvre avec le bouton de la barre d'outils ou par
:menuselection:`Extensions --> Sauvegarde automatique`. Elle affiche les réglages
**du projet en cours** ; :guilabel:`OK` les enregistre et les applique aussitôt,
:guilabel:`Annuler` ferme la fenêtre sans rien changer.

.. image:: ../_static/img/dialog_fr.png
   :alt: Fenêtre de Sauvegarde automatique
   :width: 470px

Activer la sauvegarde automatique pour ce projet
   Lance les sauvegardes du projet. Décochez la case puis :guilabel:`OK` pour les arrêter.

Intervalle
   Temps entre deux sauvegardes, de 1 à 60 minutes. Le décompte repart quand vous
   validez la fenêtre ou ouvrez le projet. Aucune copie n'est faite si le projet
   n'a pas été modifié depuis.

Enregistrer les couches en édition avant chaque sauvegarde
   Enregistre aussi les modifications des couches vecteur en cours d'édition.
   Lisez :doc:`layer_editing` avant de l'activer.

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

:guilabel:`Aide`
   Ouvre cette documentation, dans la langue de QGIS.

Projet non enregistré
---------------------

Un projet qui n'a jamais été enregistré n'a pas de fichier : la fenêtre le signale et
les réglages sont désactivés. Enregistrez le projet puis rouvrez la fenêtre.

.. image:: ../_static/img/dialog_unsaved_fr.png
   :alt: Fenêtre pour un projet non enregistré
   :width: 470px
