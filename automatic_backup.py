# -*- coding: utf-8 -*-
# ---------------------------------------------------------------------------
# Automatic Backup - QGIS plugin
# Plugin entry point: translation, menu, own toolbar.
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
from qgis.PyQt.QtGui import QDesktopServices, QIcon
try:
    from qgis.PyQt.QtGui import QAction        # Qt6
except ImportError:
    from qgis.PyQt.QtWidgets import QAction    # Qt5

from .doc import doc_url, qgis_language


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
        self.help_action = None
        self.toolbar = None
        self.manager = None
        self.dialog = None

    def initGui(self):
        # imported here so that the .ui strings are translated
        from .automatic_backup_dialog import AutomaticBackupDialog
        from .backup_manager import BackupManager

        self.menu = tr('&Automatic Backup')
        self.icons = {state: QIcon(os.path.join(self.plugin_dir, 'icons', name))
                      for state, name in ((True, 'icon.svg'), (False, 'icon_off.svg'))}
        self.action = QAction(self.icons[True], tr('Automatic Backup'), self.iface.mainWindow())
        self.action.setObjectName('AutomaticBackupAction')
        self.action.triggered.connect(self.run)
        # own toolbar, which the user can move or hide (View > Toolbars)
        self.toolbar = self.iface.addToolBar(tr('Automatic Backup'))
        self.toolbar.setObjectName('AutomaticBackupToolbar')
        self.toolbar.addAction(self.action)
        self.iface.addPluginToMenu(self.menu, self.action)
        # user guide in Help > Plugins, like the plugins of QGIS
        self.help_action = QAction(self.icons[True], 'Automatic Backup', self.iface.mainWindow())
        self.help_action.setObjectName('AutomaticBackupHelpAction')
        self.help_action.triggered.connect(self.show_help)
        self.iface.pluginHelpMenu().addAction(self.help_action)

        # the backups run as soon as the plugin is loaded, without opening the dialog
        self.manager = BackupManager(self.iface)
        self.manager.stateChanged.connect(self.show_state)
        self.manager.reload(force=True)
        self.dialog = AutomaticBackupDialog(self.manager, self.iface.mainWindow())

    def show_state(self, active, interval):
        """Coloured icon when the current project is backed up, grey otherwise."""
        if self.action is None:
            return
        self.action.setIcon(self.icons[active])
        if active:
            text = tr('Automatic Backup: every {} min').format(interval)
        else:
            text = tr('Automatic Backup: off for this project')
        self.action.setToolTip(text)
        self.action.setStatusTip(text)

    def unload(self):
        if self.manager is not None:
            self.manager.unload()
            self.manager.deleteLater()
            self.manager = None
        if self.dialog is not None:
            self.dialog.deleteLater()
            self.dialog = None
        if self.help_action is not None:
            self.iface.pluginHelpMenu().removeAction(self.help_action)
            self.help_action.deleteLater()
            self.help_action = None
        if self.action is not None:
            self.iface.removePluginMenu(self.menu, self.action)
            if self.toolbar is not None:
                self.toolbar.removeAction(self.action)
            self.action.deleteLater()
            self.action = None
        if self.toolbar is not None:
            self.toolbar.deleteLater()
            self.toolbar = None
        if self.translator is not None:
            QCoreApplication.removeTranslator(self.translator)
            self.translator = None

    def show_help(self):
        url = doc_url()
        if url is not None:
            QDesktopServices.openUrl(url)

    def run(self):
        self.dialog.load()
        self.dialog.show()
        self.dialog.raise_()
        self.dialog.activateWindow()
