"""Exercise the public initializer in a disposable copy of the template."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
MODULE = "github.com/organizyio/demo-lib"


class Starter(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shutil.copytree(ROOT / "starters", self.root / "starters")
        shutil.copy(ROOT / "Makefile", self.root)
        shutil.copytree(ROOT / "scripts", self.root / "scripts")

    def init(self, module=MODULE, package="demo", ok=True):
        run = subprocess.run([sys.executable, "scripts/init_go_library.py", module, package],
                             cwd=self.root, text=True, capture_output=True)
        self.assertEqual(run.returncode, 0 if ok else 2, run.stderr)
        return run.stderr

    def test_invalid_identity(self):
        for path, package in [("../lib", "good"), (MODULE, "type"), (MODULE, "main"),
                              (MODULE, "bad-name"), (MODULE + ".git", "ok")]:
            self.init(path, package, ok=False)
        self.assertFalse((self.root / "go.mod").exists())

    def test_collision(self):
        path = self.root / "library.go"
        path.write_text("keep")
        self.assertIn("refusing", self.init(ok=False))
        self.assertEqual(path.read_text(), "keep")
        self.assertFalse((self.root / "errors.go").exists())

    def test_symlink_parent(self):
        (self.root / "internal").symlink_to(self.root / "starters", target_is_directory=True)
        self.assertIn("unsafe", self.init(ok=False))
        self.assertFalse((self.root / "go.mod").exists())

    def test_generate(self):
        self.init()
        self.assertIn("module " + MODULE, (self.root / "go.mod").read_text())
        self.assertIn("package demo\n", (self.root / "library.go").read_text())
        self.init(ok=False)
        subprocess.run(["make", "go-check"], cwd=self.root, check=True)
        subprocess.run(["go", "test", "-bench=.", "-benchtime=1x", "./benchmarks"],
                       cwd=self.root, check=True)


if __name__ == "__main__":
    unittest.main()
