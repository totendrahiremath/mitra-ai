import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

PROJECT_DIR = Path(__file__).resolve().parents[1] / "mitra ai"
import sys
sys.path.insert(0, str(PROJECT_DIR))

import importer


class ImportResourceLimitTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.root = Path(self.temp_dir.name)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_rejects_oversized_single_file_before_parsing(self):
        source = self.root / "large.txt"
        source.write_bytes(b"12345")
        with patch.object(importer, "MAX_IMPORT_FILE_BYTES", 4):
            result = importer.import_gemini_file(str(source))
        self.assertFalse(result["success"])
        self.assertIn("size limit", result["message"])

    def test_rejects_zip_with_too_many_entries(self):
        archive = self.root / "many.zip"
        with zipfile.ZipFile(archive, "w") as zf:
            zf.writestr("one.txt", "a")
            zf.writestr("two.txt", "b")
        with patch.object(importer, "MAX_ZIP_ENTRIES", 1):
            result = importer.import_gemini_file(str(archive))
        self.assertFalse(result["success"])
        self.assertIn("too many files", result["message"])

    def test_rejects_oversized_zip_entry(self):
        archive = self.root / "large-entry.zip"
        with zipfile.ZipFile(archive, "w") as zf:
            zf.writestr("conversation.txt", "12345")
        with patch.object(importer, "MAX_ZIP_ENTRY_BYTES", 4):
            result = importer.import_gemini_file(str(archive))
        self.assertFalse(result["success"])
        self.assertIn("per-entry size limit", result["message"])

    def test_rejects_folder_over_total_size_limit_before_import(self):
        folder = self.root / "exports"
        folder.mkdir()
        (folder / "conversation.txt").write_bytes(b"12345")
        with patch.object(importer, "MAX_DIRECTORY_TOTAL_BYTES", 4):
            result = importer.import_gemini_path(str(folder))
        self.assertFalse(result["success"])
        self.assertIn("total size limit", result["message"])

    def test_rejects_folder_with_too_many_supported_files(self):
        folder = self.root / "exports"
        folder.mkdir()
        (folder / "one.txt").write_text("one", encoding="utf-8")
        (folder / "two.txt").write_text("two", encoding="utf-8")
        with patch.object(importer, "MAX_DIRECTORY_FILES", 1):
            result = importer.import_gemini_path(str(folder))
        self.assertFalse(result["success"])
        self.assertIn("too many supported files", result["message"])


if __name__ == "__main__":
    unittest.main()
