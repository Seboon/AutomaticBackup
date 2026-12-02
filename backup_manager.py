# -*- coding: utf-8 -*-
# ---------------------------------------------------------------------------
# Automatic Backup - QGIS plugin
# Backup timer and backup of the current project.
#
# Copyright (C) 2019-2026 Sébastien Poudroux / Kheper 3D
# Contact: sebastien.poudroux@kheper3d.com
#
# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation; either version 2 of the License, or
# (at your option) any later version.
# ---------------------------------------------------------------------------
"""Runs the backups of the current project, independently of the settings dialog.

The settings are reloaded when a project is opened, closed or saved under another
name, so backups start as soon as a configured project is opened.
"""

import os

from qgis.PyQt.QtCore import QCoreApplication, QObject, QTimer, pyqtSignal
from qgis.core import Qgis, QgsMessageLog, QgsProject, QgsSettings, QgsVectorLayer

from . import settings
from .backup_utils import (backup_files, dated_backup_path, dated_backup_prefix,
                           prune_backups, single_backup_path, write_project_backup)


def tr(message):
    return QCoreApplication.translate('AutomaticBackup', message)


def _level(name):
    """Qgis.Info / Qgis.MessageLevel.Info (QGIS 3 / QGIS 4)."""
    enum = getattr(Qgis, 'MessageLevel', None)
    return getattr(enum, name) if enum is not None and hasattr(enum, name) else getattr(Qgis, name)


class BackupManager(QObject):

    # (backups enabled for the current project, interval in minutes)
    stateChanged = pyqtSignal(bool, int)

    def __init__(self, iface, parent=None):
        super().__init__(parent)
        self.iface = iface
        self.store = QgsSettings()
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.run)
        self.project_path = ''
        self.config = dict(settings.DEFAULTS)
        self._writing = False
        self._cleared = True
        self._warned_storage = None
        # the project stays "modified" after a backup (see write_project_backup), so the
        # changes made since the last backup are followed with the dirtySet signal
        self._changed = True
        self._signals = []
        project = QgsProject.instance()
        for name, slot in (('cleared', self._on_cleared), ('readProject', self._on_read),
                           ('fileNameChanged', self._on_file_name_changed),
                           ('dirtySet', self._on_dirty),
                           ('aboutToBeCleared', self.backup_on_close)):
            signal = getattr(project, name, None)
            if signal is not None:
                signal.connect(slot)
                self._signals.append((signal, slot))
        app = QCoreApplication.instance()
        if app is not None:
            app.aboutToQuit.connect(self.backup_on_close)
            self._signals.append((app.aboutToQuit, self.backup_on_close))
        self._tracks_changes = hasattr(project, 'dirtySet')
        self.reload()

    def unload(self):
        self.timer.stop()
        for signal, slot in self._signals:
            try:
                signal.disconnect(slot)
            except (TypeError, RuntimeError):
                pass

    # -- project changes ---------------------------------------------------
    def _on_dirty(self, *args):
        if not self._writing:
            self._changed = True

    def _on_cleared(self):
        if not self._writing:
            self._cleared = True
            self.reload()

    def _on_read(self, *args):
        if not self._writing:
            self._cleared = False
            self.reload()

    def _on_file_name_changed(self, *args):
        if self._writing:
            return
        new_path = QgsProject.instance().fileName()
        # "Save As": the new project file keeps the settings of the former one
        if (not self._cleared and self.project_path and new_path
                and new_path != self.project_path
                and not settings.has_settings(self.store, new_path)):
            settings.save(self.store, new_path, self.config)
        self._cleared = False
        self.reload()

    def reload(self, force=False):
        """Read the settings of the current project and (re)start the timer if needed."""
        path = QgsProject.instance().fileName()
        config = settings.load(self.store, path) if path else dict(settings.DEFAULTS)
        changed = force or path != self.project_path or config != self.config
        if path != self.project_path:
            self._changed = QgsProject.instance().isDirty()
        self.project_path, self.config = path, config
        active = bool(path and config['enabled'])
        if not active:
            self.timer.stop()
        elif changed or not self.timer.isActive():
            self.timer.start(int(config['Interval']) * 60000)
        self.stateChanged.emit(active, int(config['Interval']))

    # -- backup ----------------------------------------------------------
    def run(self):
        if self._writing:
            return
        project = QgsProject.instance()
        if project.fileName() != self.project_path:
            self.reload()
            return
        if not (self.project_path and self.config['enabled']):
            self.timer.stop()
            return
        if self._is_stored_in_database(project):
            return
        try:
            if self.config['SaveLayersInEditMode']:
                problems = self.commit_edited_layers()
                if problems:
                    self.warn(tr('Could not save the layers in edit mode, '
                                 'the project backup was skipped: ') + '; '.join(problems))
                    return
            self.backup(project)
        except Exception as error:  # noqa: BLE001 - reported to the user, never raised in QGIS
            self.warn(tr('Automatic backup failed: ') + str(error))

    def backup_now(self, config):
        """Backup requested from the dialog: a copy is written even without changes."""
        project = QgsProject.instance()
        if not project.fileName() or self._writing or self._is_stored_in_database(project):
            return False
        saved_config, self.config = self.config, dict(config)
        self.project_path = project.fileName()
        try:
            if config['SaveLayersInEditMode']:
                problems = self.commit_edited_layers()
                if problems:
                    self.warn(tr('Could not save the layers in edit mode, '
                                 'the project backup was skipped: ') + '; '.join(problems))
                    return False
            self.backup(project, force=True)
            return True
        except Exception as error:  # noqa: BLE001 - reported to the user
            self.warn(tr('Automatic backup failed: ') + str(error))
            return False
        finally:
            self.config = saved_config

    def backup_on_close(self, *args):
        """Last backup when the project is closed (new project, other project, quitting QGIS).

        The layers are never saved here: the user may just have chosen not to save them.
        """
        if self._writing or not self.project_path:
            return
        project = QgsProject.instance()
        if (project.fileName() != self.project_path or not self.config['enabled']
                or not self.config['SaveOnClose'] or not self._needs_backup(project)):
            return
        if self._is_stored_in_database(project):
            return
        try:
            self.backup(project)
        except Exception as error:  # noqa: BLE001 - never raised while QGIS closes a project
            self.warn(tr('Automatic backup failed: ') + str(error))

    def _is_stored_in_database(self, project):
        """Projects stored in a GeoPackage or PostgreSQL have no project file to copy."""
        storage = project.projectStorage() if hasattr(project, 'projectStorage') else None
        if storage is None:
            return False
        if self._warned_storage != self.project_path:
            self._warned_storage = self.project_path
            self.warn(tr('This project is stored in a database or a GeoPackage: '
                         'Automatic Backup only copies project files (.qgs, .qgz).'))
        return True

    def commit_edited_layers(self):
        """Save the modified vector layers of the project and keep them in edit mode."""
        problems = []
        for layer in QgsProject.instance().mapLayers().values():
            if not (isinstance(layer, QgsVectorLayer) and layer.isEditable()
                    and layer.isModified()):
                continue
            try:
                committed = layer.commitChanges(False)   # QGIS >= 3.16: stay in edit mode
            except TypeError:
                committed = layer.commitChanges() and layer.startEditing()
            if not committed:
                errors = layer.commitErrors() if hasattr(layer, 'commitErrors') else []
                detail = ', '.join(errors) or tr('the data provider refused the changes')
                problems.append('{} ({})'.format(layer.name(), detail))
            elif not layer.isEditable() and not layer.startEditing():
                problems.append('{} ({})'.format(layer.name(), tr('could not resume editing')))
        return problems

    def _needs_backup(self, project):
        return project.isDirty() and self._changed

    def backup(self, project, force=False):
        path = self.project_path
        config = self.config
        if not config['AlternateSave']:
            if force or self._needs_backup(project):
                target = single_backup_path(path)
                compare = None if force else target
                if self._write(project, path, target, compare_path=compare) == 'created':
                    self.success(target)
            return

        directory = (config['RecordPath'] or '').strip()
        if not directory or not os.path.isdir(directory):
            self.warn(tr('The backup folder does not exist: ') + directory)
            return
        suffix = os.path.splitext(path)[1] or '.qgs'
        existing = backup_files(directory, dated_backup_prefix(path), suffix)
        if force or self._needs_backup(project):
            latest = max(existing, key=os.path.getmtime) if existing and not force else None
            target = dated_backup_path(path, directory)
            if self._write(project, path, target, compare_path=latest) == 'created':
                existing.append(target)
                self.success(target)
        failed = prune_backups(existing, config['NumberOfRecords'], config['RetentionDays'])
        if failed:
            self.warn(tr('Some old backups could not be deleted: ') + ', '.join(failed))

    def _write(self, project, path, target, compare_path):
        self._writing = True
        try:
            status = write_project_backup(project, path, target, compare_path=compare_path)
        finally:
            self._writing = False
        if self._tracks_changes:
            self._changed = False
        return status

    # -- messages ----------------------------------------------------------
    def success(self, path):
        self._message(tr('Project saved to: ') + path, 'Success', 4)

    def warn(self, message):
        self._message(message, 'Warning', 10)

    def _message(self, message, level, duration):
        try:
            QgsMessageLog.logMessage(message, tr('Automatic Backup'),
                                     _level('Info' if level == 'Success' else level))
            self.iface.messageBar().pushMessage(tr('Automatic Backup'), message,
                                                _level(level), duration)
        except RuntimeError:
            pass    # QGIS is closing: the message bar may already be gone
