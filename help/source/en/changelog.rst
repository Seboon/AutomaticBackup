Changelog
=========

1.3
---

* :guilabel:`About` tab in the dialog (link to the help, version, author), instead of the
  :guilabel:`Help` button.
* Plugin help also in the QGIS :menuselection:`Help --> Plugins` menu.

1.2
---

* Compatible with **QGIS 4** (Qt6), still compatible with QGIS 3.22 and later.
* Settings specific to each project; :guilabel:`Save As…` keeps them.
* Backups start as soon as a configured project is opened, without opening the dialog.
* The project stays marked as modified after a backup: QGIS still asks to save it
  when closing.
* Dated copies: age limit, date and time to the minute in the names, no copy if nothing changed.
* Layers in edit mode: all the modified layers of the project are saved and stay in
  edit mode.
* Projects stored in a database or a GeoPackage are reported instead of failing.
* :guilabel:`Cancel` no longer leaves unconfirmed settings in use.
* Dialog rebuilt, showing the name of the backup file.
* French and English interface and documentation, following the QGIS language.
* The plugin has its own toolbar.
* New SVG icon, greyed out when backup is off for the project; the tooltip gives
  the interval.
* Last copy when the project is closed (option, checked by default).
* :guilabel:`Back up now` button.

1.1
---

* Qt6 / QGIS 4 conversion (thanks to lapineige).

1.0
---

* Settings kept when QGIS is reopened.
