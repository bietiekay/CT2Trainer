"""Interrupted Master document writes preserve the old bytes."""
from __future__ import annotations

import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from ct2trainer.native.atomic_files import atomic_write_bytes
from ct2trainer.native.master_trainer.table_analysis import save_analysis_document
from ct2trainer.native.master_trainer.table_attach import (
    AttachRefusal, save_attach_document)
from ct2trainer.native.master_trainer.table_autoload import (
    AutoLoadRefusal, save_autoload_document)
from ct2trainer.native.master_trainer.table_index import (
    RootIndexSet, TableIndex, save_index, save_index_set)
from ct2trainer.native.master_trainer.table_notes import (
    NotesRefusal, save_notes_document)


class AtomicFileTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.path = self.root / "state.json"

    def test_replace_failure_preserves_existing_bytes_and_removes_temp(self):
        self.path.write_bytes(b"old")
        with patch("ct2trainer.native.atomic_files.os.replace",
                   side_effect=OSError("replace refused")):
            with self.assertRaisesRegex(OSError, "replace refused"):
                atomic_write_bytes(self.path, b"new")
        self.assertEqual(self.path.read_bytes(), b"old")
        self.assertEqual(list(self.root.iterdir()), [self.path])

    def test_fsync_failure_preserves_existing_bytes_and_removes_temp(self):
        self.path.write_bytes(b"old")
        with patch("ct2trainer.native.atomic_files.os.fsync",
                   side_effect=OSError("sync refused")):
            with self.assertRaisesRegex(OSError, "sync refused"):
                atomic_write_bytes(self.path, b"new")
        self.assertEqual(self.path.read_bytes(), b"old")
        self.assertEqual(list(self.root.iterdir()), [self.path])

    def test_each_master_save_preserves_a_refused_existing_file(self):
        root = str(self.root / "tables")
        cases = (
            (save_analysis_document, {"schema": 1, "tables": {}}),
            (save_attach_document, {"schema": 1, "tables": {}}),
            (save_autoload_document, {"schema": 1, "tables": {}}),
            (save_notes_document, {"schema": 1, "tables": {}}),
            (save_index, TableIndex(root, {})),
            (save_index_set, RootIndexSet([TableIndex(root, {})])),
        )
        for index, (save, payload) in enumerate(cases):
            with self.subTest(save=save.__name__):
                path = self.root / f"document-{index}.json"
                path.write_bytes(b"corrupt original")
                with self.assertRaises((ValueError, OSError)):
                    save(payload, path)
                self.assertEqual(path.read_bytes(), b"corrupt original")
                self.assertEqual(list(self.root.glob(path.name + ".*.tmp")), [])

    def test_user_sidecars_name_an_interrupted_save(self):
        cases = (
            (save_attach_document, AttachRefusal),
            (save_autoload_document, AutoLoadRefusal),
            (save_notes_document, NotesRefusal),
        )
        for index, (save, refusal) in enumerate(cases):
            with self.subTest(save=save.__name__):
                path = self.root / f"sidecar-{index}.json"
                payload = {"schema": 1, "tables": {}}
                save(payload, path)
                before = path.read_bytes()
                with patch("ct2trainer.native.atomic_files.os.replace",
                           side_effect=OSError("replace refused")):
                    with self.assertRaises(refusal) as ctx:
                        save(payload, path)
                self.assertIn("write refused", str(ctx.exception))
                self.assertEqual(path.read_bytes(), before)
