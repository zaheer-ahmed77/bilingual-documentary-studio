import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..",
                                "skills", "bilingual-documentary-studio",
                                "scripts"))
import manifest  # noqa: E402


class Args:
    pass


class TestManifest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.project = os.path.join(self.tmp.name, "film")
        args = Args()
        args.project, args.title = self.project, "Test Film"
        args.lines, args.seconds_per_line, args.force = 5, 5.8, False
        manifest.cmd_init(args)

    def tearDown(self):
        self.tmp.cleanup()

    def _asset(self, rel):
        path = os.path.join(self.project, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "wb") as f:
            f.write(b"x" * 2048)
        return path

    def test_init_creates_schema(self):
        data = manifest.load(self.project)
        self.assertEqual(data["lines"], 5)
        self.assertEqual(data["duration_s"], 29.0)
        self.assertEqual(set(data["assets"]), set(manifest.KINDS))

    def test_register_and_status(self):
        data = manifest.load(self.project)
        manifest.register(data, "image", 1, self._asset("images/img001.jpg"))
        manifest.save(self.project, data)
        st = manifest.status(manifest.load(self.project))
        self.assertEqual(st["kinds"]["image"]["done"], 1)
        self.assertEqual(st["kinds"]["image"]["missing"], [2, 3, 4, 5])
        self.assertFalse(st["complete"])

    def test_register_rejects_missing_file(self):
        data = manifest.load(self.project)
        with self.assertRaises(SystemExit):
            manifest.register(data, "image", 1, "/nonexistent/img.jpg")

    def test_register_rejects_out_of_range_line(self):
        data = manifest.load(self.project)
        with self.assertRaises(SystemExit):
            manifest.register(data, "image", 99, self._asset("images/x.jpg"))

    def test_scan_registers_conventional_files(self):
        for i in range(1, 6):
            self._asset(f"images/img{i:03d}.jpg")
            self._asset(f"audio/en/line{i:03d}.mp3")
        args = Args()
        args.project = self.project
        manifest.cmd_scan(args)
        st = manifest.status(manifest.load(self.project))
        self.assertEqual(st["kinds"]["image"]["done"], 5)
        self.assertEqual(st["kinds"]["en"]["done"], 5)
        self.assertEqual(st["kinds"]["ur"]["done"], 0)

    def test_manifest_json_roundtrip(self):
        with open(manifest.manifest_path(self.project)) as f:
            data = json.load(f)
        self.assertEqual(data["title"], "Test Film")


if __name__ == "__main__":
    unittest.main()
