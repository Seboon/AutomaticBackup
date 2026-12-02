Number and age of the copies
============================

These settings only apply to the **dated copies** (see :ref:`en-backup-files`).

.. figure:: ../_static/img/rotation_en.png
   :alt: Copies kept and deleted
   :width: 100%

   Example with 5 copies at most and a maximum age of 30 days: the copies older than
   30 days are deleted, then only the 5 most recent ones are kept.

Maximum copies
   After each backup, only the most recent copies are kept, up to this number
   (1 to 60). The oldest ones are deleted.

Delete copies older than
   Copies older than this number of days are deleted, even if the maximum number is
   not reached. ``never`` (0) disables this limit.

Both limits apply together: a copy is kept if it is **both** among the most recent
**and** recent enough.

Which files are concerned?
--------------------------

Only the files of the folder that start with ``<project name>_backup_`` and have the
extension of the project are counted and deleted. The other files of the folder are
never touched: several projects can share the same backup folder.

The age of a copy is its **modification date**. The age limit is checked at each
interval, even when the project has not been modified.

.. note::

   A locked copy (open in another program) or a read-only folder prevent the
   deletion: a warning is shown and the number of copies may temporarily exceed the
   limit.

How many copies to keep?
------------------------

With a 10-minute interval and 12 copies, you can go back up to 2 hours of actual work
(a copy is only created when the project has been modified). To also keep the
previous days, increase the number of copies and add an age limit, for example
60 copies and 14 days.
