How it works
============

Settings per project
--------------------

The settings are stored in your QGIS profile, **separately for each project**,
according to the path of its file. Two projects can have different intervals and
folders.

* When a configured project is **opened**, the backups start without opening the dialog.
* When the project is **closed** or another one is opened, they stop or follow the
  settings of the new project.
* :menuselection:`Project --> Save As…` keeps the settings for the new file, if it did
  not have its own yet.
* A project **moved or renamed** outside QGIS is seen as a new project: open the
  dialog again to configure it.

The settings of version 1.0 (shared by all projects) are used as starting values for
a project that does not have its own settings yet.

The open project is not changed
-------------------------------

To write a copy, QGIS has to save the project under another name. The plugin
immediately restores the original name and the **modified** state of the project: the
asterisk stays in the title bar and QGIS still asks you to save when closing.

Closing the project
-------------------

With the :guilabel:`Also back up when the project is closed` option, the plugin writes a
last copy just before QGIS closes the project: new project, another project opened or
QGIS closed. This happens **after** the "Save changes?" question: if you answered
"Discard" by mistake, the last version is in the backup.

Nothing is written if the project has not changed since the last copy. The layers in
edit mode are never saved at that moment.

.. note::

   In single file mode, this last copy replaces ``<project>_backup``. To also keep the
   previous versions, use the dated copies.

Messages
--------

Each backup and each problem are reported in the message bar and in the
:menuselection:`View --> Panels --> Log Messages` panel, **Automatic Backup** tab:
handy to check afterwards that the copies are made.

Projects stored in a database
-----------------------------

A project stored **in a GeoPackage or a PostgreSQL database** has no file to copy:
the plugin says so once and does nothing. Back up the database itself.
