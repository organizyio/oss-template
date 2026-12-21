"""Render the optional GitHub Go library starter into a fresh checkout."""
import argparse
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "starters/go-library"
RESERVED = set("""
break default func interface select case defer go map struct chan else goto
package switch const fallthrough if range type continue for import return var
main init
""".split())


def render(root: Path, module: str, package: str) -> None:
    if not re.fullmatch(r"github\.com/[a-zA-Z0-9][a-zA-Z0-9-]*/[a-zA-Z0-9][a-zA-Z0-9_.-]*", module):
        raise ValueError("expected github.com/owner/repository")
    if module.endswith((".", ".git")) or re.search(r"/v[0-9]+$", module):
        raise ValueError("use a repository name without a version suffix or .git")
    if not re.fullmatch("[a-z][a-z0-9]*", package) or package in RESERVED:
        raise ValueError("choose a lowercase Go library package name")
    if any((root / name).exists() for name in ("go.sum", "go.work")):
        raise ValueError("existing Go project detected")
    files = {}
    for src in sorted(SOURCE.rglob("*.tmpl")):
        out = root / src.relative_to(SOURCE).with_suffix("")
        for parent in out.relative_to(root).parents:
            folder = root / parent
            if folder.is_symlink() or (folder.exists() and not folder.is_dir()):
                raise ValueError(f"unsafe directory {folder}")
        if out.exists() or out.is_symlink():
            raise ValueError(f"refusing to replace {out}")
        files[out] = src.read_text().replace("@MODULE@", module).replace("@PACKAGE@", package)
    if root / "go.mod" not in files:
        raise ValueError("incomplete Go starter")
    for out, text in files.items():
        out.parent.mkdir(parents=True, exist_ok=True)
        with out.open("x", encoding="utf-8") as stream:
            stream.write(text)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("module")
    cli.add_argument("package")
    args = cli.parse_args()
    try:
        render(ROOT, args.module, args.package)
    except (ValueError, OSError) as exc:
        cli.error(str(exc))
    print("Generated Go library. Run make go-check.")
