# -*- coding: utf-8 -*-
# ---------------------------------------------------------------------------
# Automatic Backup - QGIS plugin
# Automatic backups of the QGIS project file.
#
# Copyright (C) 2019-2026 Sébastien Poudroux / Kheper 3D
# Contact: sebastien.poudroux@kheper3d.com
#
# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation; either version 2 of the License, or
# (at your option) any later version.
# ---------------------------------------------------------------------------


def classFactory(iface):  # pylint: disable=invalid-name
    """Load the AutomaticBackup class (called by QGIS)."""
    from .automatic_backup import AutomaticBackup
    return AutomaticBackup(iface)
