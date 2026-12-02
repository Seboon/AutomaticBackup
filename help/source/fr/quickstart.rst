Première sauvegarde
===================

Ce tutoriel met en place la sauvegarde automatique d'un projet en une minute.

#. Ouvrez votre projet QGIS. S'il est nouveau, **enregistrez-le d'abord**
   (:kbd:`Ctrl+S`) : les réglages sont propres à chaque projet enregistré.
#. Cliquez sur le bouton **Sauvegarde automatique** de la barre d'outils.
#. Cochez :guilabel:`Activer la sauvegarde automatique pour ce projet` et
   choisissez l'intervalle, par exemple 10 min.
#. Pour garder un historique, cochez
   :guilabel:`Conserver des copies datées dans un dossier`, choisissez le dossier
   avec le bouton :guilabel:`…` et le nombre maximal de copies.
#. Cliquez sur :guilabel:`OK`.

.. image:: ../_static/img/dialog_fr.png
   :alt: Fenêtre de Sauvegarde automatique
   :width: 470px

Toutes les 10 minutes, si le projet a été modifié, une copie est écrite et la
barre de messages de QGIS l'indique :

   *Projet sauvegardé dans : E:/Sauvegardes/QGIS/Site_A_backup_2026-12-02_10-40-00.qgz*

.. tip::

   Les réglages sont **mémorisés pour ce projet** : à sa prochaine ouverture, les
   sauvegardes reprennent toutes seules, sans rouvrir la fenêtre.

La sauvegarde ne remplace pas l'enregistrement du projet : continuez à enregistrer
avec :kbd:`Ctrl+S`. QGIS vous demandera toujours d'enregistrer le projet en le fermant.
