Layers in edit mode
===================

A project backup does not save the **pending changes** of the layers: until you click
:guilabel:`Save Layer Edits`, they only exist in the memory of QGIS.

The :guilabel:`Save the layers in edit mode before each backup` option saves these
changes at each interval, before writing the copy of the project:

* every vector layer of the project in edit mode **and** modified is saved, visible
  or not;
* the layers **stay in edit mode**: you keep digitizing without interruption.

.. warning::

   The changes are **really written to the data** (GeoPackage, shapefile,
   database…), as if you saved them yourself. It is not a separate copy: they can no
   longer be discarded with :guilabel:`Rollback Edits`, and the undo history of the
   layer is cleared. Only enable this option if an automatic save suits your data.

If a layer cannot be saved (constraint not met, locked data…), the copy of the
project **is not made** for this interval and the message bar shows the layer and the
error. Fix the problem: the backup resumes at the next interval.

.. note::

   With automatic transaction groups (project properties, :guilabel:`Data Sources`),
   saving one layer saves all the layers of the same database.
