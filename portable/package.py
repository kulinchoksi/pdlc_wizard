"""Build an allowlisted, reproducible release from the reviewed working tree."""
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile, ZipInfo

from install import FILES, SOURCE, checked

ROOT = Path(__file__).resolve().parent
ARCHIVE = "product-compass-0.1.0-rc.1.zip"


def build(output):
    paths = [Path("install.py"), Path("README.md")]
    paths.extend(SOURCE.relative_to(ROOT) / name for name in FILES)
    with ZipFile(output, "x") as archive:
        for path in paths:
            raw = checked(ROOT, path).read_text(encoding="utf8")
            archive.writestr(ZipInfo(path.as_posix()), raw.encode("utf8"))
    return sha256(output.read_bytes()).hexdigest()


if __name__ == "__main__":
    print(build(Path(ARCHIVE)), ARCHIVE)
