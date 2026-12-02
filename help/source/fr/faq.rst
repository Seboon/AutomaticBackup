Questions fréquentes
====================

Aucune sauvegarde n'apparaît
----------------------------

* Le projet est-il **enregistré** ? Un projet sans fichier n'est pas sauvegardé.
* La case :guilabel:`Activer la sauvegarde automatique pour ce projet` est-elle cochée
  **pour ce projet** ? Les réglages sont propres à chaque projet.
* Le projet a-t-il été **modifié** depuis la dernière sauvegarde ? Sans modification,
  aucune copie n'est faite.
* L'intervalle est-il écoulé ? La première copie arrive après un intervalle complet.
* Le dossier des copies datées existe-t-il encore, et avez-vous le droit d'y écrire ?
* Consultez le journal des messages, onglet **Sauvegarde automatique**.

Les réglages ont disparu
------------------------

Le projet a sans doute été déplacé ou renommé en dehors de QGIS : il est vu comme un
nouveau projet. Configurez-le de nouveau (voir :doc:`behaviour`).

Les anciennes copies ne sont pas supprimées
-------------------------------------------

Seules les copies nommées ``<nom du projet>_backup_…`` avec l'extension du projet sont
gérées. Une copie ouverte dans un autre logiciel ou un dossier en lecture seule
empêchent la suppression : un avertissement l'indique.

Mes données sont-elles sauvegardées ?
-------------------------------------

Non : seul le fichier de projet est copié. Les données des couches (GeoPackage,
shapefiles, rasters, bases) doivent être sauvegardées par ailleurs. L'option
:doc:`layer_editing` enregistre les modifications en cours dans ces données, mais n'en
fait pas de copie.

QGIS ne me demande plus d'enregistrer en quittant
-------------------------------------------------

C'était le cas avant la version 1.2 : une sauvegarde automatique faisait croire à QGIS
que le projet était enregistré. Depuis la 1.2, le projet reste marqué comme modifié.

Une copie est apparue alors que je n'ai rien enregistré
-------------------------------------------------------

C'est la copie faite à la fermeture du projet (voir :doc:`behaviour`). Décochez
:guilabel:`Sauvegarder aussi à la fermeture du projet` si vous n'en voulez pas.

Le plugin est en anglais
------------------------

L'interface et l'aide suivent la langue de QGIS : français si QGIS est en français,
anglais sinon. Après un changement de langue, redémarrez QGIS.
