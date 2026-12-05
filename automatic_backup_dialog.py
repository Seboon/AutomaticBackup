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

import configparser
import os

from qgis.PyQt import uic
from qgis.PyQt.QtCore import QCoreApplication, QSize, Qt
from qgis.PyQt.QtGui import QIcon, QImage, QPainter, QPixmap
from qgis.PyQt.QtSvg import QSvgRenderer
from qgis.PyQt.QtWidgets import (QDialog, QFileDialog, QHBoxLayout, QLabel, QMessageBox,
                                 QSizePolicy, QVBoxLayout)
from qgis.core import QgsProject

from . import settings
from .backup_utils import dated_backup_prefix, single_backup_path, TIMESTAMP_PATTERN
from .doc import doc_url

FORM_CLASS, _ = uic.loadUiType(os.path.join(
    os.path.dirname(__file__), 'automatic_backup_dialog_base.ui'))


ICONS = os.path.join(os.path.dirname(__file__), 'icons')
LOGO_WIDTH = 190  # logical pixels


def tr(message):
    return QCoreApplication.translate('AutomaticBackup', message)


class AutomaticBackupDialog(QDialog, FORM_CLASS):

    def __init__(self, manager, parent=None):
        super().__init__(parent)
        self.setupUi(self)
        self.manager = manager
        self.project_path = ''
        self.buttonBox.accepted.connect(self.accept)
        self.browseButton.clicked.connect(self.select_directory)
        self.saveNowButton.clicked.connect(self.backup_now)
        self.enableAutoSave.toggled.connect(self.update_state)
        self.enableAlternateBox.toggled.connect(self.update_state)
        self.folderLineEdit.textChanged.connect(self.update_state)
        # left menu, like the QGIS options: Backup and About pages
        for row, icon in ((0, 'icon.svg'), (1, 'info.png')):
            self.menu_widget.item(row).setIcon(QIcon(os.path.join(ICONS, icon)))
        self.menu_widget.currentRowChanged.connect(self.stackedWidget.setCurrentIndex)
        self.menu_widget.currentRowChanged.connect(lambda row: self.saveNowButton.setVisible(row == 0))
        self.menu_widget.setCurrentRow(0)
        self.menu_widget.setFixedWidth(self.menu_widget.sizeHintForColumn(0)
                                       + 2 * self.menu_widget.frameWidth() + 12)
        self.set_documentation_link()
        self.build_author_box()
        # the dialog is sized for the larger of the two pages
        self.about_page.layout().activate()
        self.about_page.setMinimumSize(self.about_page.sizeHint())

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
        self.menu_widget.setCurrentRow(0)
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

    # -- About page -------------------------------------------------------------
    def set_documentation_link(self):
        """Help box: link to the user guide (local copy in the QGIS language, or online)."""
        self.HelpLabel.setText(tr('The user guide of the plugin:'))
        url = doc_url()
        if url is None:
            self.HelpWebLink.setText(tr('Documentation not available'))
            return
        self.HelpWebLink.setTextFormat(Qt.TextFormat.RichText)
        self.HelpWebLink.setText('<a href="{}">{}</a>'.format(url.toString(), tr('Open the documentation')))
        self.HelpWebLink.setToolTip(url.toString())
        self.HelpWebLink.setOpenExternalLinks(True)

    @staticmethod
    def plugin_metadata():
        """Values of metadata.txt ([general] section)."""
        parser = configparser.ConfigParser(interpolation=None)
        try:
            parser.read(os.path.join(os.path.dirname(__file__), 'metadata.txt'), encoding='utf-8')
            return dict(parser['general'])
        except (configparser.Error, KeyError, OSError):
            return {}

    def logo(self):
        """Kheper 3D logo, rendered from its SVG at the screen resolution."""
        label = QLabel(self.AuthorGroupBox)
        renderer = QSvgRenderer(os.path.join(ICONS, 'logoKheper3D.svg'))
        if not renderer.isValid():
            label.setText('Kheper 3D')
            return label
        default = renderer.defaultSize()
        size = QSize(LOGO_WIDTH, round(LOGO_WIDTH * default.height() / max(1, default.width())))
        ratio = self.devicePixelRatioF()
        image = QImage(size * ratio, QImage.Format.Format_ARGB32_Premultiplied)
        image.fill(Qt.GlobalColor.transparent)
        painter = QPainter(image)
        renderer.render(painter)
        painter.end()
        pixmap = QPixmap.fromImage(image)
        pixmap.setDevicePixelRatio(ratio)
        label.setPixmap(pixmap)
        label.setFixedSize(size)
        return label

    def build_author_box(self):
        """Author box: logo on the left; plugin, author, contacts and copyright on the right."""
        box = self.AuthorGroupBox
        meta = self.plugin_metadata()
        email = meta.get('email', 'sebastien.poudroux@kheper3d.com')
        title = QLabel('<b>Automatic Backup</b>&nbsp;&nbsp;' + tr('version {}').format(meta.get('version', '')), box)
        font = title.font()
        font.setPointSizeF(font.pointSizeF() * 1.25)
        title.setFont(font)
        description = QLabel(tr('Automatic backup of your QGIS projects, with dated copies.'), box)
        description.setWordWrap(True)
        author = QLabel('<b>Sébastien Poudroux</b><br>Kheper 3D', box)
        website = QLabel('<a href="https://kheper3d.com">kheper3d.com</a>', box)
        mail = QLabel('<a href="mailto:{0}">{0}</a>'.format(email), box)
        for link in (website, mail):
            link.setOpenExternalLinks(True)
        copyright_label = QLabel('© 2019-2026 Sébastien Poudroux / Kheper 3D<br>'
                                 + tr('Licence: GNU GPL v2 or later'), box)
        small = copyright_label.font()
        small.setPointSizeF(small.pointSizeF() * 0.9)
        copyright_label.setFont(small)
        copyright_label.setStyleSheet('color: #6b6b6b;')

        texts = QVBoxLayout()
        texts.setSpacing(4)
        texts.addWidget(title)
        texts.addWidget(description)
        texts.addSpacing(8)
        for widget in (author, website, mail):
            texts.addWidget(widget)
        texts.addStretch(1)
        texts.addSpacing(10)
        texts.addWidget(copyright_label)
        description.setMinimumWidth(240)
        layout = QHBoxLayout(box)
        layout.setContentsMargins(12, 12, 12, 12)
        layout.setSpacing(18)
        layout.addWidget(self.logo(), 0, Qt.AlignmentFlag.AlignVCenter)
        layout.addLayout(texts, 1)
        box.setSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
