Frequently asked questions
==========================

No backup appears
-----------------

* Is the project **saved**? A project without a file is not backed up.
* Is :guilabel:`Enable automatic backup for this project` checked **for this
  project**? The settings belong to each project.
* Has the project been **modified** since the last backup? Without changes, no copy
  is made.
* Has the interval elapsed? The first copy comes after a full interval.
* Does the folder of the dated copies still exist, and can you write to it?
* Look at the log messages, **Automatic Backup** tab.

The settings have disappeared
-----------------------------

The project was probably moved or renamed outside QGIS: it is seen as a new project.
Configure it again (see :doc:`behaviour`).

Old copies are not deleted
--------------------------

Only the copies named ``<project name>_backup_…`` with the project extension are
managed. A copy open in another program or a read-only folder prevent the deletion:
a warning says so.

Is my data backed up?
---------------------

No: only the project file is copied. The data of the layers (GeoPackage, shapefiles,
rasters, databases) must be backed up separately. The :doc:`layer_editing` option
saves the pending changes into this data, but does not copy it.

QGIS no longer asks me to save when quitting
--------------------------------------------

That was the case before version 1.2: an automatic backup made QGIS believe the
project was saved. Since 1.2, the project stays marked as modified.

A copy appeared although I saved nothing
----------------------------------------

It is the copy made when the project was closed (see :doc:`behaviour`). Uncheck
:guilabel:`Also back up when the project is closed` if you do not want it.

The plugin is in French (or English)
------------------------------------

The interface and the guide follow the QGIS language: French if QGIS is in French,
English otherwise. After changing the language, restart QGIS.
