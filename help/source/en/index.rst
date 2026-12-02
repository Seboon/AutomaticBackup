Automatic Backup
================

*Version française :* `documentation en français <../fr/index.html>`_

**Automatic Backup** is a QGIS plugin that saves a copy of the **project file** at a
regular interval, without touching the project you are working on.

.. figure:: ../_static/img/modes_en.png
   :alt: Single file or dated copies
   :width: 100%

   Two ways to back up: one ``_backup`` file next to the project, replaced each
   time, or a history of dated copies in a folder.

The plugin lets you:

* back up the project every 1 to 60 minutes, with settings specific to each project;
* keep a single backup file or a history of dated copies;
* limit the number of copies and delete the oldest ones;
* save the layers in edit mode at the same time;
* write a last copy when the project is closed, or a copy on demand;
* resume the backups as soon as a configured project is opened.

.. attention::

   The plugin copies the **project file** (``.qgs``, ``.qgz``): layers, styles,
   layouts… but **not the data** of the layers (GeoPackage, shapefiles, rasters,
   databases). Back them up separately.

Where to start?
---------------

* First use: :doc:`installation` then :doc:`quickstart`.
* Every option in detail: :doc:`interface`.
* Single file or dated copies: :doc:`backup_files` and :doc:`retention`.
* Recovering a project after a problem: :doc:`restore`.
* A backup does not happen: :doc:`faq`.

.. toctree::
   :caption: Getting started
   :hidden:

   installation
   quickstart
   interface

.. toctree::
   :caption: Backups
   :hidden:

   backup_files
   retention
   layer_editing
   restore

.. toctree::
   :caption: Going further
   :hidden:

   behaviour

.. toctree::
   :caption: Help
   :hidden:

   faq
   changelog
