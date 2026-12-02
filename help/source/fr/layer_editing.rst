Couches en édition
==================

Une sauvegarde de projet n'enregistre pas les **modifications en cours** des couches :
tant que vous n'avez pas cliqué sur :guilabel:`Enregistrer les modifications de la couche`,
elles ne sont que dans la mémoire de QGIS.

L'option :guilabel:`Enregistrer les couches en édition avant chaque sauvegarde`
enregistre ces modifications à chaque échéance, avant d'écrire la copie du projet :

* toutes les couches vecteur du projet en mode édition **et** modifiées sont
  enregistrées, qu'elles soient visibles ou non ;
* elles **restent en mode édition** : vous continuez à numériser sans interruption.

.. warning::

   Les modifications sont **réellement écrites dans les données** (GeoPackage,
   shapefile, base de données…), comme si vous les enregistriez vous-même. Ce n'est pas
   une copie à part : on ne peut plus les abandonner avec
   :guilabel:`Annuler les modifications`, et la pile d'annulation de la couche est vidée.
   N'activez cette option que si un enregistrement automatique convient à vos données.

Si une couche ne peut pas être enregistrée (contrainte non respectée, données
verrouillées…), la copie du projet **n'est pas faite** pour cette échéance et la
barre de messages indique la couche et l'erreur. Corrigez le problème : la
sauvegarde reprendra à l'échéance suivante.

.. note::

   Avec les transactions automatiques (propriétés du projet, :guilabel:`Données sources`),
   enregistrer une couche enregistre toutes les couches de la même base.
