Restoring a backup
==================

A backup is a normal QGIS project: open it like any other project.

#. In QGIS, :menuselection:`Project --> Open…`.
#. Choose the backup: ``Site_A_backup.qgz`` next to the project, or the dated copy
   you want in the backup folder (the most recent has the latest date).
#. Check the project, then :menuselection:`Project --> Save As…` in place of the
   original project (or under a new name).

.. tip::

   Do not work directly in the backup copy: it could be deleted by the limit on the
   number of copies. Save it under another name first.

Layers not found
----------------

If the project uses **relative paths** (the QGIS default), the paths of a dated copy
are relative to the **backup folder**. Opened from that folder, QGIS normally finds
the layers; once saved in place of the original project, the paths are recomputed.

If QGIS reports unavailable layers, use the :guilabel:`Handle Unavailable Layers`
dialog to point to the right folder, or set the project to absolute paths (project
properties, :guilabel:`General`).
