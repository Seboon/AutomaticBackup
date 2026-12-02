# -*- coding: utf-8 -*-
"""Tests without QGIS:  python -m unittest discover -s tests -v"""
import os
import sys
import tempfile
import unittest
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import settings  # noqa: E402
from backup_utils import (backup_files, dated_backup_path, dated_backup_prefix,  # noqa: E402
                          prune_backups, single_backup_path, write_project_backup)


class FakeProject:
    def __init__(self, content=b'project', dirty=True):
        self.path = None
        self.content = content
        self.fail = False
        self.dirty = dirty

    def setFileName(self, path):
        self.path = path

    def isDirty(self):
        return self.dirty

    def setDirty(self, value=True):
        self.dirty = value

    def write(self):
        if self.fail:
            return False
        with open(self.path, 'wb') as stream:
            stream.write(self.content)
        self.dirty = False          # like QgsProject.write()
        return True


class FakeStore(dict):
    def contains(self, key):
        return key in self

    def value(self, key, default=None):
        return self.get(key, default)

    def setValue(self, key, value):
        self[key] = value


class BackupUtilsTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.directory = self.temp.name

    def tearDown(self):
        self.temp.cleanup()

    def make_file(self, name, content=b'x', modified=None):
        path = os.path.join(self.directory, name)
        with open(path, 'wb') as stream:
            stream.write(content)
        if modified is not None:
            os.utime(path, (modified, modified))
        return path

    def test_names(self):
        self.assertEqual(single_backup_path('/d/Site_A.qgz'), '/d/Site_A_backup.qgz')
        self.assertEqual(dated_backup_prefix('/d/Site_A.qgs'), 'Site_A_backup_')
        now = datetime(2026, 12, 2, 10, 40, 0)
        first = dated_backup_path('/d/Site_A.qgz', self.directory, now)
        self.assertEqual(os.path.basename(first), 'Site_A_backup_2026-12-02_10-40-00.qgz')
        open(first, 'w').close()
        second = dated_backup_path('/d/Site_A.qgz', self.directory, now)
        self.assertEqual(os.path.basename(second), 'Site_A_backup_2026-12-02_10-40-00_1.qgz')

    def test_backup_matching_uses_project_prefix_and_extension(self):
        expected = self.make_file('Map_backup_20260101.qgz')
        self.make_file('Map_backup_notes.qgs')
        self.make_file('Other_backup_20260101.qgz')
        self.assertEqual(backup_files(self.directory, 'Map_backup_', '.qgz'), [expected])

    def test_pruning_keeps_newest_configured_count(self):
        files = [self.make_file('backup_{}.qgs'.format(i), modified=100 + i) for i in range(4)]
        self.assertEqual(prune_backups(files, keep_count=2), [])
        self.assertEqual(sum(os.path.exists(path) for path in files), 2)
        self.assertTrue(os.path.exists(files[-1]))
        self.assertTrue(os.path.exists(files[-2]))

    def test_pruning_removes_expired_files(self):
        now = datetime(2026, 1, 10, 12).timestamp()
        expired = self.make_file('old.qgs', modified=now - 3 * 86400)
        current = self.make_file('new.qgs', modified=now - 3600)
        prune_backups([expired, current], keep_count=5, retention_days=2,
                      now=datetime.fromtimestamp(now))
        self.assertFalse(os.path.exists(expired))
        self.assertTrue(os.path.exists(current))

    def test_backup_keeps_project_name_and_modified_state(self):
        project = FakeProject(b'new', dirty=True)
        target = os.path.join(self.directory, 'backup.qgs')
        self.assertEqual(write_project_backup(project, 'original.qgs', target), 'created')
        self.assertEqual(project.path, 'original.qgs')
        self.assertTrue(project.dirty, 'QGIS would no longer ask to save the project')
        with open(target, 'rb') as stream:
            self.assertEqual(stream.read(), b'new')
        self.assertEqual(os.listdir(self.directory), ['backup.qgs'])

    def test_identical_project_is_not_rewritten(self):
        existing = self.make_file('backup.qgs', content=b'same')
        project = FakeProject(b'same')
        result = write_project_backup(project, 'original.qgs', existing, compare_path=existing)
        self.assertEqual(result, 'unchanged')
        self.assertEqual(project.path, 'original.qgs')
        self.assertEqual(os.listdir(self.directory), ['backup.qgs'])

    def test_backup_write_failure_restores_original_path(self):
        project = FakeProject()
        project.fail = True
        with self.assertRaises(IOError):
            write_project_backup(project, 'original.qgs',
                                 os.path.join(self.directory, 'backup.qgs'))
        self.assertEqual(project.path, 'original.qgs')
        self.assertTrue(project.dirty)
        self.assertEqual(os.listdir(self.directory), [])


class SettingsTests(unittest.TestCase):
    def test_per_project_settings(self):
        store = FakeStore()
        settings.save(store, '/d/A.qgz', dict(settings.DEFAULTS, enabled=True, Interval=10))
        self.assertTrue(settings.load(store, '/d/A.qgz')['enabled'])
        self.assertEqual(settings.load(store, '/d/A.qgz')['Interval'], 10)
        self.assertFalse(settings.load(store, '/d/B.qgz')['enabled'])
        self.assertTrue(settings.has_settings(store, '/d/A.qgz'))
        self.assertFalse(settings.has_settings(store, '/d/B.qgz'))

    def test_legacy_global_settings_and_string_values(self):
        store = FakeStore({'AutomaticBackup/enabled': 'true', 'AutomaticBackup/Interval': '15',
                           'AutomaticBackup/NumberOfRecords': 'abc'})
        config = settings.load(store, '/d/A.qgz')
        self.assertTrue(config['enabled'])
        self.assertEqual(config['Interval'], 15)
        self.assertEqual(config['NumberOfRecords'], 5)

    def test_unsaved_project_uses_defaults(self):
        self.assertEqual(settings.load(FakeStore(), ''), settings.DEFAULTS)


if __name__ == '__main__':
    unittest.main()
