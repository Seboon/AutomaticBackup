First backup
============

This tutorial sets up the automatic backup of a project in a minute.

#. Open your QGIS project. If it is new, **save it first** (:kbd:`Ctrl+S`): the
   settings belong to each saved project.
#. Click the **Automatic Backup** button in the toolbar.
#. Check :guilabel:`Enable automatic backup for this project` and choose the
   interval, for example 10 min.
#. To keep a history, check :guilabel:`Keep dated copies in a folder`, choose the
   folder with the :guilabel:`…` button and the maximum number of copies.
#. Click :guilabel:`OK`.

.. image:: ../_static/img/dialog_en.png
   :alt: Automatic Backup dialog
   :width: 470px

Every 10 minutes, if the project has been modified, a copy is written and the QGIS
message bar says so:

   *Project saved to: E:/Backups/QGIS/Site_A_backup_2026-12-02_10-40-00.qgz*

.. tip::

   The settings are **stored for this project**: the next time you open it, the
   backups resume on their own, without opening the dialog again.

The backup does not replace saving the project: keep saving with :kbd:`Ctrl+S`.
QGIS still asks you to save the project when closing it.
