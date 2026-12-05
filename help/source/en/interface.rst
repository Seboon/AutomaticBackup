The settings dialog
===================

The dialog opens with the button of the **Automatic Backup** toolbar or from
:menuselection:`Plugins --> Automatic Backup`. It shows the settings **of the current
project**; :guilabel:`OK` saves and applies them at once, :guilabel:`Cancel` closes
the dialog without changing anything.

.. image:: ../_static/img/dialog_en.png
   :alt: Automatic Backup dialog
   :width: 560px

Enable automatic backup for this project
   Starts the backups of the project. Uncheck it and click :guilabel:`OK` to stop them.

Interval
   Time between two backups, from 1 to 60 minutes. The countdown restarts when you
   confirm the dialog or open the project. No copy is made if the project has not
   been modified in the meantime.

Save the layers in edit mode before each backup
   Also saves the changes of the vector layers in edit mode. Read
   :doc:`layer_editing` before enabling it.

Also back up when the project is closed
   When the project is closed (new project, another project opened, QGIS closed) and it
   has been modified since the last backup, a last copy is written. Even if you answer
   "Discard", this last version can still be recovered. The layers in edit mode are
   **not** saved at that moment. Checked by default.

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

:guilabel:`Back up now`
   Saves the settings and writes a copy of the project right away, even if it has not
   been modified and even if automatic backup is not enabled: handy before a risky
   operation.

About page
----------

The :guilabel:`About` tab, on the left of the dialog, gives the link to this
documentation (in the QGIS language), the version of the plugin and the contact details
of the author. The documentation also opens from the QGIS
:menuselection:`Help --> Plugins --> Automatic Backup` menu.

.. image:: ../_static/img/dialog_about_en.png
   :alt: About page
   :width: 560px

Toolbar button
--------------

The icon shows the state of the current project:

* |on| in colour: automatic backup is on; the tooltip gives the interval;
* |off| in grey: it is off for this project (or the project is not saved).

.. |on| image:: ../_static/img/plugin_icon.svg
   :width: 20px

.. |off| image:: ../_static/img/plugin_icon_off.svg
   :width: 20px

Unsaved project
---------------

A project that has never been saved has no file: the dialog says so and the settings
are disabled. Save the project and open the dialog again.

.. image:: ../_static/img/dialog_unsaved_en.png
   :alt: Dialog for an unsaved project
   :width: 560px
