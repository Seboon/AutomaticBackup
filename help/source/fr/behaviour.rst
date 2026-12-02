Fonctionnement
==============

Réglages par projet
-------------------

Les réglages sont enregistrés dans votre profil QGIS, **séparément pour chaque projet**,
d'après le chemin de son fichier. Deux projets peuvent avoir des intervalles et des
dossiers différents.

* À l'**ouverture** d'un projet configuré, les sauvegardes démarrent sans ouvrir la fenêtre.
* À la **fermeture** du projet ou à l'ouverture d'un autre, elles s'arrêtent ou suivent
  les réglages du nouveau projet.
* :menuselection:`Projet --> Enregistrer sous…` garde les réglages pour le nouveau
  fichier, s'il n'en avait pas déjà.
* Un projet **déplacé ou renommé** hors de QGIS est vu comme un nouveau projet :
  rouvrez la fenêtre pour le configurer.

Les réglages de la version 1.0 (communs à tous les projets) servent de valeurs de
départ pour un projet qui n'a pas encore ses propres réglages.

Le projet ouvert n'est pas modifié
----------------------------------

Pour écrire une copie, QGIS doit enregistrer le projet sous un autre nom. Le plugin
remet aussitôt le nom d'origine et l'état **modifié** du projet : l'astérisque reste
dans la barre de titre et QGIS vous demande toujours d'enregistrer en fermant.

Fermeture du projet
-------------------

Avec l'option :guilabel:`Sauvegarder aussi à la fermeture du projet`, le plugin écrit
une dernière copie juste avant que QGIS ferme le projet : nouveau projet, ouverture d'un
autre projet ou fermeture de QGIS. Cela se passe **après** la question « Enregistrer les
modifications ? » : si vous avez répondu « Ne pas enregistrer » par erreur, la dernière
version est dans la sauvegarde.

Rien n'est écrit si le projet n'a pas changé depuis la dernière copie. Les couches en
édition ne sont jamais enregistrées à ce moment-là.

.. note::

   En mode fichier unique, cette dernière copie remplace ``<projet>_backup``. Si vous
   voulez garder aussi les versions précédentes, utilisez les copies datées.

Messages
--------

Chaque sauvegarde et chaque problème sont signalés dans la barre de messages et dans
le panneau :menuselection:`Vue --> Panneaux --> Journal des messages`, onglet
**Sauvegarde automatique** : pratique pour vérifier après coup que les copies se font.

Projets enregistrés dans une base
---------------------------------

Un projet enregistré **dans un GeoPackage ou une base PostgreSQL** n'a pas de fichier
à copier : le plugin le signale une fois et ne fait rien. Sauvegardez la base elle-même.
