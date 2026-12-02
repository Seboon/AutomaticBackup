# -*- coding: utf-8 -*-
# ---------------------------------------------------------------------------
# Automatic Backup - QGIS plugin
# Backup settings, stored separately for each saved project.
#
# Copyright (C) 2019-2026 Sébastien Poudroux / Kheper 3D
# Contact: sebastien.poudroux@kheper3d.com
#
# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation; either version 2 of the License, or
# (at your option) any later version.
# ---------------------------------------------------------------------------
"""Per-project settings in the QGIS user profile.

The functions take a ``store`` with the ``contains`` / ``value`` / ``setValue``
methods of QSettings, so that they can be tested without QGIS.
"""

import hashlib
import os

ROOT = 'AutomaticBackup'
DEFAULTS = {
    'enabled': False,
    'AlternateSave': False,
    'SaveLayersInEditMode': False,
    'SaveOnClose': True,
    'Interval': 5,
    'NumberOfRecords': 5,
    'RecordPath': '',
    'RetentionDays': 0,
}
BOOLEANS = ('enabled', 'AlternateSave', 'SaveLayersInEditMode', 'SaveOnClose')
INTEGERS = {'Interval': (1, 60), 'NumberOfRecords': (1, 60), 'RetentionDays': (0, 3650)}


def _normalized(project_path):
    return os.path.normcase(os.path.abspath(project_path))


def _key(project_path, name):
    project_id = hashlib.sha256(_normalized(project_path).encode('utf-8')).hexdigest()
    return '{}/projects/{}/{}'.format(ROOT, project_id, name)


def _candidate_keys(project_path, name):
    """Current key, then the keys of the former versions (read only)."""
    yield _key(project_path, name)
    old_id = _normalized(project_path).replace('\\', '_').replace('/', '_').replace(':', '_')
    yield '{}/projects/{}/{}'.format(ROOT, old_id, name)   # first per-project build
    yield '{}/{}'.format(ROOT, name)                        # 1.0: one setting for all projects


def _as_bool(value):
    return str(value).strip().lower() in ('true', '1', 'yes')


def _as_int(value, name):
    low, high = INTEGERS[name]
    try:
        return min(high, max(low, int(value)))
    except (TypeError, ValueError):
        return DEFAULTS[name]


def has_settings(store, project_path):
    return bool(project_path) and store.contains(_key(project_path, 'enabled'))


def load(store, project_path):
    """Settings of a project (defaults for an unsaved project)."""
    config = dict(DEFAULTS)
    if not project_path:
        return config
    for name in DEFAULTS:
        for key in _candidate_keys(project_path, name):
            if store.contains(key):
                value = store.value(key)
                if name in BOOLEANS:
                    config[name] = _as_bool(value)
                elif name in INTEGERS:
                    config[name] = _as_int(value, name)
                else:
                    config[name] = str(value or '')
                break
    return config


def save(store, project_path, config):
    if not project_path:
        return
    for name in DEFAULTS:
        store.setValue(_key(project_path, name), config.get(name, DEFAULTS[name]))
