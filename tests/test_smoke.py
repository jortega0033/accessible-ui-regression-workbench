import importlib
import subprocess
import sys
import unittest

import app

MODULES = ["cli", "manifest", "profile", "runner", "checks", "store", "compare", "reports", "server"]


class ModuleImports(unittest.TestCase):
    def test_each_module_imports(self):
        for name in MODULES:
            with self.subTest(module=name):
                importlib.import_module(f"app.{name}")


class Cli(unittest.TestCase):
    def run_app(self, *args):
        return subprocess.run([sys.executable, "-m", "app", *args], capture_output=True, text=True)

    def test_help(self):
        r = self.run_app("--help")
        self.assertEqual(r.returncode, 0)
        self.assertIn("usage:", r.stdout)

    def test_version(self):
        r = self.run_app("--version")
        self.assertEqual(r.returncode, 0)
        self.assertIn(app.__version__, r.stdout)

    def test_setup_stub_exits_non_zero(self):
        r = self.run_app("setup")
        self.assertEqual(r.returncode, 1)
        self.assertIn("not implemented yet: see #2", r.stderr)


if __name__ == "__main__":
    unittest.main()
