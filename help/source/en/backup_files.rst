.. _en-backup-files:

Backup files
============

.. figure:: ../_static/img/modes_en.png
   :alt: Single file or dated copies
   :width: 100%

Single file
-----------

By default, the plugin writes **a single file** next to the project, with the
``_backup`` suffix: for ``Site_A.qgz``, the backup is ``Site_A_backup.qgz``. Each new
backup replaces the previous one.

It is the simplest protection against a QGIS crash. But if a mistake goes unnoticed
(a layer removed by accident, for example), it is copied into the next backup.

Dated copies
------------

With :guilabel:`Keep dated copies in a folder`, each backup creates a new file in
the chosen folder, named with the date and time:

``Site_A_backup_2026-12-02_10-40.qgz``

If two copies are made in the same minute (with :guilabel:`Back up now`, for example),
the second one gets the ``_1`` suffix.

You keep a **history** and can go back to the state of the project an hour or a day
ago. The number of copies and their age are limited: see :doc:`retention`.

.. tip::

   Choose a folder on **another drive** than the project (external drive, server,
   synchronised folder): the copies then survive a failure of the working drive.

Format
------

The backup has the same format as the project: ``.qgz`` for a ``.qgz`` project,
``.qgs`` for a ``.qgs`` project. Layer paths, styles, layouts, map views and project
properties are stored in it, as in a normal save.

When is a copy written?
-----------------------

At each interval, **if the project has been modified** (asterisk in the QGIS title
bar). Otherwise nothing is written: no identical copy.

Two other moments, as you choose:

* when the **project is closed**, if it has been modified since the last copy (option
  :guilabel:`Also back up when the project is closed`);
* **on demand**, with the :guilabel:`Back up now` button.

The file is first written under a temporary name in the destination folder, then
renamed: an interrupted backup never leaves a half-written file in place of the
previous one.
