# -*- coding: utf-8 -*-
# ---------------------------------------------------------------------------
# Automatic Backup - QGIS plugin
# Settings dialog of the current project.
#
# Copyright (C) 2019-2026 Sébastien Poudroux / Kheper 3D
# Contact: sebastien.poudroux@kheper3d.com
#
# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation; either version 2 of the License, or
# (at your option) any later version.
# ---------------------------------------------------------------------------
"""The dialog only edits the settings; BackupManager runs the backups."""

import os

from qgis.PyQt import uic
from qgis.PyQt.QtCore import QCoreApplication
from qgis.PyQt.QtGui import QDesktopServices
from qgis.PyQt.QtWidgets import QDialog, QFileDialog, QMessageBox
from qgis.core import QgsProject

from . import settings
from .backup_utils import dated_backup_prefix, single_backup_path, TIMESTAMP_PATTERN
from .doc import doc_url

FORM_CLASS, _ = uic.loadUiType(os.path.join(
    os.path.dirname(__file__), 'automatic_backup_dialog_base.ui'))


def tr(message):
    return QCoreApplication.translate('AutomaticBackup', message)


class AutomaticBackupDialog(QDialog, FORM_CLASS):

    def __init__(self, manager, parent=None):
        super().__init__(parent)
        self.setupUi(self)
        self.manager = manager
        self.project_path = ''
        self.buttonBox.accepted.connect(self.accept)
        self.buttonBox.helpRequested.connect(self.show_help)
        self.browseButton.clicked.connect(self.select_directory)
        self.saveNowButton.clicked.connect(self.backup_now)
        self.enableAutoSave.toggled.connect(self.update_state)
        self.enableAlternateBox.toggled.connect(self.update_state)
        self.folderLineEdit.textChanged.connect(self.update_state)

    def load(self):
        """Show the settings of the current project (called before each opening)."""
        self.project_path = QgsProject.instance().fileName()
        config = settings.load(self.manager.store, self.project_path)
        self.enableAutoSave.setChecked(config['enabled'])
        self.intervalSpinBox.setValue(config['Interval'])
        self.enableSaveLayers.setChecked(config['SaveLayersInEditMode'])
        self.saveOnCloseBox.setChecked(config['SaveOnClose'])
        self.enableAlternateBox.setChecked(config['AlternateSave'])
        self.folderLineEdit.setText(config['RecordPath'])
        self.recordSpinBox.setValue(config['NumberOfRecords'])
        self.retentionSpinBox.setValue(config['RetentionDays'])
        self.update_state()
        self.adjustSize()

    def update_state(self, *args):
        saved = bool(self.project_path)
        enabled = saved and self.enableAutoSave.isChecked()
        self.unsavedLabel.setVisible(not saved)
        self.enableAutoSave.setEnabled(saved)
        self.saveNowButton.setEnabled(saved)
        for widget in (self.intervalLabel, self.intervalSpinBox, self.enableSaveLayers,
                       self.saveOnCloseBox, self.enableAlternateBox):
            widget.setEnabled(enabled)
        self.targetLabel.setVisible(enabled)
        if not enabled:
            return
        if self.enableAlternateBox.isChecked():
            name = '{}{}{}'.format(dated_backup_prefix(self.project_path), TIMESTAMP_PATTERN,
                                   os.path.splitext(self.project_path)[1])
            folder = self.folderLineEdit.text().strip() or '…'
            self.targetLabel.setText(tr('Dated copies: {}').format(os.path.join(folder, name)))
        else:
            self.targetLabel.setText(tr('Backup file: {}').format(
                single_backup_path(self.project_path)))

    def select_directory(self):
        folder = QFileDialog.getExistingDirectory(
            self, tr('Choose the backup folder'),
            self.folderLineEdit.text() or os.path.dirname(self.project_path))
        if folder:
            self.folderLineEdit.setText(folder)

    def config(self):
        return {
            'enabled': self.enableAutoSave.isChecked(),
            'AlternateSave': self.enableAlternateBox.isChecked(),
            'SaveLayersInEditMode': self.enableSaveLayers.isChecked(),
            'SaveOnClose': self.saveOnCloseBox.isChecked(),
            'Interval': self.intervalSpinBox.value(),
            'NumberOfRecords': self.recordSpinBox.value(),
            'RecordPath': self.folderLineEdit.text().strip(),
            'RetentionDays': self.retentionSpinBox.value(),
        }

    def save_settings(self, check_folder):
        """Store and apply the settings; False if the folder of the dated copies is missing."""
        config = self.config()
        if check_folder and config['AlternateSave'] and not os.path.isdir(config['RecordPath']):
            QMessageBox.warning(self, tr('Automatic Backup'),
                                tr('Please choose an existing backup folder.'))
            return False
        settings.save(self.manager.store, self.project_path, config)
        self.manager.reload(force=True)
        return True

    def accept(self):
        if not self.project_path or self.save_settings(self.enableAutoSave.isChecked()):
            super().accept()

    def backup_now(self):
        if self.project_path and self.save_settings(True):
            self.manager.backup_now(self.config())

    def show_help(self):
        url = doc_url()
        if url is not None:
            QDesktopServices.openUrl(url)
