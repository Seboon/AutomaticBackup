# -*- coding: utf-8 -*-
# ---------------------------------------------------------------------------
# Automatic Backup - QGIS plugin
# Plugin entry point: translation, menu, toolbar button.
#
# Copyright (C) 2019-2026 Sébastien Poudroux / Kheper 3D
# Contact: sebastien.poudroux@kheper3d.com
#
# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation; either version 2 of the License, or
# (at your option) any later version.
# ---------------------------------------------------------------------------
import os

from qgis.PyQt.QtCore import QCoreApplication, QTranslator
from qgis.PyQt.QtGui import QIcon
try:
    from qgis.PyQt.QtGui import QAction        # Qt6
except ImportError:
    from qgis.PyQt.QtWidgets import QAction    # Qt5

from .doc import qgis_language


def tr(message):
    return QCoreApplication.translate('AutomaticBackup', message)


class AutomaticBackup:
    """QGIS plugin implementation."""

    def __init__(self, iface):
        self.iface = iface
        self.plugin_dir = os.path.dirname(__file__)
        self.translator = None
        # French interface when QGIS is in French, English otherwise
        locale_path = os.path.join(self.plugin_dir, 'i18n',
                                   'AutomaticBackup_{}.qm'.format(qgis_language()))
        if os.path.exists(locale_path):
            translator = QTranslator()
            if translator.load(locale_path):
                QCoreApplication.installTranslator(translator)
                self.translator = translator
        self.action = None
        self.manager = None
        self.dialog = None

    def initGui(self):
        # imported here so that the .ui strings are translated
        from .automatic_backup_dialog import AutomaticBackupDialog
        from .backup_manager import BackupManager

        self.menu = tr('&Automatic Backup')
        self.action = QAction(QIcon(os.path.join(self.plugin_dir, 'icons', 'icon.svg')),
                              tr('Automatic Backup'), self.iface.mainWindow())
        self.action.setObjectName('AutomaticBackupAction')
        self.action.setStatusTip(tr('Automatic backup settings of the current project'))
        self.action.triggered.connect(self.run)
        self.iface.addToolBarIcon(self.action)
        self.iface.addPluginToMenu(self.menu, self.action)

        # the backups run as soon as the plugin is loaded, without opening the dialog
        self.manager = BackupManager(self.iface)
        self.dialog = AutomaticBackupDialog(self.manager, self.iface.mainWindow())

    def unload(self):
        if self.manager is not None:
            self.manager.unload()
            self.manager.deleteLater()
            self.manager = None
        if self.dialog is not None:
            self.dialog.deleteLater()
            self.dialog = None
        if self.action is not None:
            self.iface.removePluginMenu(self.menu, self.action)
            self.iface.removeToolBarIcon(self.action)
            self.action.deleteLater()
            self.action = None
        if self.translator is not None:
            QCoreApplication.removeTranslator(self.translator)
            self.translator = None

    def run(self):
        self.dialog.load()
        self.dialog.show()
        self.dialog.raise_()
        self.dialog.activateWindow()
