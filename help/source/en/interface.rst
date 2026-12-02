The settings dialog
===================

The dialog opens with the toolbar button or from
:menuselection:`Plugins --> Automatic Backup`. It shows the settings **of the current
project**; :guilabel:`OK` saves and applies them at once, :guilabel:`Cancel` closes
the dialog without changing anything.

.. image:: ../_static/img/dialog_en.png
   :alt: Automatic Backup dialog
   :width: 470px

Enable automatic backup for this project
   Starts the backups of the project. Uncheck it and click :guilabel:`OK` to stop them.

Interval
   Time between two backups, from 1 to 60 minutes. The countdown restarts when you
   confirm the dialog or open the project. No copy is made if the project has not
   been modified in the meantime.

Save the layers in edit mode before each backup
   Also saves the changes of the vector layers in edit mode. Read
   :doc:`layer_editing` before enabling it.

Keep dated copies in a folder
   Without this option, a single ``<project>_backup`` file is replaced next to the
   project. With it, each backup creates a new dated copy in the chosen folder
   (see :doc:`backup_files`):

   * :guilabel:`Folder`: existing folder where the copies are written;
   * :guilabel:`Maximum copies`: beyond that, the oldest copies are deleted;
   * :guilabel:`Delete copies older than`: maximum age in days, ``never`` (0) for no
     age limit. See :doc:`retention`.

Information line
   Below the options, the dialog shows the name of the file that will be written.

:guilabel:`Help`
   Opens this documentation, in the QGIS language.

Unsaved project
---------------

A project that has never been saved has no file: the dialog says so and the settings
are disabled. Save the project and open the dialog again.

.. image:: ../_static/img/dialog_unsaved_en.png
   :alt: Dialog for an unsaved project
   :width: 470px
