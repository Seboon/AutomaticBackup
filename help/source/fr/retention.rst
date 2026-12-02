Nombre et âge des copies
========================

Ces réglages ne concernent que les **copies datées** (voir :ref:`fr-backup-files`).

.. figure:: ../_static/img/rotation_fr.png
   :alt: Copies conservées et supprimées
   :width: 100%

   Exemple avec 5 copies au maximum et 30 jours d'âge maximal : les copies de plus
   de 30 jours sont supprimées, puis seules les 5 plus récentes sont gardées.

Nombre maximal de copies
   Après chaque sauvegarde, seules les copies les plus récentes sont gardées,
   jusqu'à ce nombre (1 à 60). Les plus anciennes sont supprimées.

Supprimer les copies de plus de
   Les copies plus anciennes que ce nombre de jours sont supprimées, même si le
   nombre maximal n'est pas atteint. ``jamais`` (0) désactive cette limite.

Les deux limites s'appliquent ensemble : une copie est gardée si elle est **à la fois**
parmi les plus récentes **et** assez jeune.

Quels fichiers sont concernés ?
-------------------------------

Seuls les fichiers du dossier qui commencent par ``<nom du projet>_backup_`` et ont
l'extension du projet sont comptés et supprimés. Les autres fichiers du dossier ne
sont jamais touchés : plusieurs projets peuvent partager le même dossier de sauvegarde.

L'âge d'une copie est celui de sa **date de modification**. La limite d'âge est
vérifiée à chaque échéance, même quand le projet n'a pas été modifié.

.. note::

   Une copie verrouillée (ouverte dans un autre logiciel) ou un dossier en lecture
   seule empêchent la suppression : un avertissement s'affiche et le nombre de copies
   peut dépasser temporairement la limite.

Combien de copies garder ?
--------------------------

Avec un intervalle de 10 minutes et 12 copies, vous remontez jusqu'à 2 heures de
travail effectif (une copie n'est créée que si le projet a été modifié). Pour garder
aussi les jours précédents, augmentez le nombre de copies et ajoutez une limite
d'âge, par exemple 60 copies et 14 jours.
