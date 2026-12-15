import ast
from pathlib import Path
import unittest
from unittest.mock import patch

import entry_with_update

ROOT = Path(__file__).resolve().parents[1]


class MaintenanceTests(unittest.TestCase):
    def test_local_entrypoint(self):
        with patch.object(entry_with_update.runpy, "run_path") as launch:
            entry_with_update.main()
            launch.assert_called_once_with(str(ROOT / "launch.py"), run_name="__main__")

    def test_default_transport_and_local_source(self):
        source = (ROOT / "launch.py").read_text(encoding="utf8")
        ast.parse(source)
        self.assertNotIn("_create_unverified_context", source)
        self.assertNotIn("System ARGV", source)
        self.assertIn("127.0.0.1:7865:7865", (ROOT / "docker-compose.yml").read_text())
        self.assertNotIn("git clone", (ROOT / "Dockerfile").read_text())

    def test_license_and_credits_present(self):
        self.assertIn("Version 3, 29 June 2007", (ROOT / "LICENSE").read_text())
        self.assertTrue((ROOT / "ldm_patched/licenses-3rd/comfyui").is_file())
        for name in ("ehristoforu/DeFooocus", "lllyasviel/Fooocus"):
            self.assertIn(name, (ROOT / "readme.md").read_text(encoding="utf8"))
