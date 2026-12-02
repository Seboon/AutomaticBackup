# -*- coding: utf-8 -*-
# ---------------------------------------------------------------------------
# Automatic Backup - QGIS plugin
# Filesystem helpers, independent of QGIS so that they can be unit tested.
#
# Copyright (C) 2019-2026 Sébastien Poudroux / Kheper 3D
# Contact: sebastien.poudroux@kheper3d.com
#
# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation; either version 2 of the License, or
# (at your option) any later version.
# ---------------------------------------------------------------------------
"""Backup file names, atomic project writing and rotation of the dated copies."""

import hashlib
import os
import tempfile
from datetime import datetime, timedelta

TIMESTAMP_FORMAT = '%Y-%m-%d_%H-%M-%S'
TIMESTAMP_PATTERN = 'YYYY-MM-DD_hh-mm-ss'   # the same, as shown to the user


def single_backup_path(project_path):
    """``/data/Survey.qgz`` -> ``/data/Survey_backup.qgz``."""
    stem, suffix = os.path.splitext(project_path)
    return '{}_backup{}'.format(stem, suffix or '.qgs')


def dated_backup_prefix(project_path):
    """Prefix shared by every dated copy of a project: ``Survey_backup_``."""
    return os.path.splitext(os.path.basename(project_path))[0] + '_backup_'


def dated_backup_path(project_path, directory, now=None):
    """New dated copy name, made unique if a file of that name already exists."""
    suffix = os.path.splitext(project_path)[1] or '.qgs'
    stamp = (now or datetime.now()).strftime(TIMESTAMP_FORMAT)
    base = os.path.join(directory, dated_backup_prefix(project_path) + stamp)
    path, index = base + suffix, 1
    while os.path.exists(path):
        path = '{}_{}{}'.format(base, index, suffix)
        index += 1
    return path


def backup_files(directory, prefix, suffix):
    """Dated copies of a project found in a directory (same prefix and extension)."""
    if not os.path.isdir(directory):
        return []
    suffix = suffix.lower()
    return [os.path.join(directory, name) for name in os.listdir(directory)
            if name.startswith(prefix) and name.lower().endswith(suffix)
            and os.path.isfile(os.path.join(directory, name))]


def file_hash(path):
    digest = hashlib.sha256()
    with open(path, 'rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(chunk)
    return digest.digest()


def write_project_backup(project, original_path, backup_path, compare_path=None):
    """Write the project to ``backup_path`` without changing the open project.

    The project is first written to a temporary file in the target folder (same
    extension, so that QGIS writes the same format), then moved in place. Whatever
    happens, the project gets its original file name back and stays "modified" if it
    was: QGIS clears that flag when it writes a project, and the user would no longer
    be asked to save the real project when closing QGIS.

    Returns ``created`` or ``unchanged`` (same content as ``compare_path``).
    """
    directory = os.path.dirname(os.path.abspath(backup_path))
    suffix = os.path.splitext(backup_path)[1] or '.qgs'
    was_dirty = project.isDirty() if hasattr(project, 'isDirty') else False
    descriptor, temporary_path = tempfile.mkstemp(
        prefix='.automaticbackup-', suffix=suffix, dir=directory)
    os.close(descriptor)
    try:
        project.setFileName(temporary_path)
        if not project.write():
            raise IOError('QGIS could not write the project backup')
    except Exception:
        _remove_quietly(temporary_path)
        raise
    finally:
        project.setFileName(original_path)
        if was_dirty and hasattr(project, 'setDirty'):
            project.setDirty(True)

    try:
        if compare_path and os.path.isfile(compare_path):
            if file_hash(temporary_path) == file_hash(compare_path):
                return 'unchanged'
        os.replace(temporary_path, backup_path)
        return 'created'
    finally:
        if os.path.exists(temporary_path):
            _remove_quietly(temporary_path)


def prune_backups(paths, keep_count, retention_days=0, now=None):
    """Delete expired copies, then keep only the ``keep_count`` most recent ones.

    Returns the paths that could not be deleted. ``retention_days`` = 0 disables
    the age limit.
    """
    now = now or datetime.now()
    keep_count = max(1, int(keep_count))
    retention_days = max(0, int(retention_days))
    existing = [path for path in paths if os.path.isfile(path)]
    existing.sort(key=os.path.getmtime, reverse=True)
    expired = []
    if retention_days:
        cutoff = (now - timedelta(days=retention_days)).timestamp()
        expired = [path for path in existing if os.path.getmtime(path) < cutoff]
    expired_set = set(expired)
    remaining = [path for path in existing if path not in expired_set]
    failed = []
    for path in expired + remaining[keep_count:]:
        try:
            os.remove(path)
        except OSError:
            failed.append(path)
    return failed


def _remove_quietly(path):
    try:
        os.remove(path)
    except OSError:
        pass
