# Automatic Backup

QGIS plugin that saves a copy of the **project file** at a regular interval, without
touching the project you are working on. Settings are stored separately for each project
and backups start as soon as a configured project is opened.

![Single file or dated copies](help/source/_static/img/modes_en.png)

## Features

- one backup file next to the project (`<project>_backup.qgz`), or dated copies in a folder
- maximum number of copies and optional age limit for the dated copies
- no new backup when the project has not been modified
- optional saving of the layers in edit mode before each backup (they stay in edit mode)
- last copy when the project is closed, *Back up now* button
- own toolbar, with an icon showing whether the current project is backed up
- the project stays marked as modified: QGIS still asks you to save it when closing
- messages in the QGIS message bar and in the log panel
- French and English interface and user guide

The plugin copies the project file (`.qgs`, `.qgz`), **not the data** of the layers.

Compatible with **QGIS 3.22+ and QGIS 4** (Qt5 and Qt6). No external dependency.

## Installation

From QGIS: *Plugins ‣ Manage and Install Plugins…*, search for **Automatic Backup**.

## Documentation

User guide in French and English: <https://seboon.github.io/AutomaticBackup/>
(sources in `help/source`, Sphinx). It is also included in the plugin package and opens
from the *About* tab of the dialog and from *Help ‣ Plugins ‣ Automatic Backup*.

## Development

```bash
python -m unittest discover -s tests -v   # tests without QGIS
python scripts/update_translations.py     # update i18n/*.ts, compile the .qm files
pip install -r help/requirements.txt      # Sphinx, for the documentation
python make_release.py                    # -> dist/AutomaticBackup-master_<version>.zip
```

`python make_release.py --doc-only` builds the documentation only (`help/build/html`).
The documentation is published on GitHub Pages by `.github/workflows/docs.yml`.

## Publishing a version

1. Update `version` and `changelog` in `metadata.txt` (and `help/source/*/changelog.rst`).
2. Publish a GitHub release whose tag is that version (e.g. `1.2`).
3. `.github/workflows/release.yml` builds the zip, attaches it to the release and uploads
   it to plugins.qgis.org, using the `QGIS_PLUGIN_TOKEN` repository secret (a token
   created in the *Tokens* tab of the plugin page on plugins.qgis.org). Without the secret,
   upload the zip attached to the release by hand.

The package folder is `AutomaticBackup-master`, the plugin id of version 1.0 on
plugins.qgis.org, so that existing users receive the update.

## License

Copyright (C) 2019-2026 Sébastien Poudroux / Kheper 3D.
Released under the GNU General Public License v2 or later, see [LICENSE](LICENSE).
