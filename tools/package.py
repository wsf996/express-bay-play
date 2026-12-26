"""Build the offline game with Python 3.8+ and no third-party modules.

Run "python3 tools/package.py" locally or supply the expected vX.Y.Z tag.
The output directory contains only the ZIP and its SHA-256 sidecar on a clean build.
"""
import argparse
import hashlib
from html.parser import HTMLParser
from pathlib import Path
import re
import tempfile
import zipfile


ROOT = Path(__file__).resolve().parents[1]
FILES = ("index.html", "THIRD_PARTY_NOTICES.md", "开始试玩.txt")
STAMP = (2000, 1, 1, 0, 0, 0)
NUMBER = r"(?:0|[1-9][0-9]*)"


class VersionMeta(HTMLParser):
    """Inspect the HTML head, never version-like strings in script text."""

    def __init__(self):
        super().__init__()
        self.in_head = False
        self.versions = []

    def handle_starttag(self, tag, attrs):
        if tag == "head":
            self.in_head = True
        if tag == "body":
            self.in_head = False
        if tag == "meta" and self.in_head:
            names = [(value or "").lower() for key, value in attrs if key == "name"]
            if "version" in names:
                values = [value for key, value in attrs if key == "content"]
                if len(names) != 1 or len(values) != 1 or not values[0]:
                    raise SystemExit("Malformed version meta tag in index.html")
                self.versions.append(values[0])

    def handle_endtag(self, tag):
        if tag == "head":
            self.in_head = False


def read_input(name):
    path = ROOT / name
    if path.is_symlink() or not path.is_file():
        raise SystemExit("Expected a regular file: " + name)
    data = path.read_bytes()
    if not data.strip():
        raise SystemExit("Empty input: " + name)
    # Git checkouts with automatic line endings must produce the same archive.
    return data.replace(b"\r\n", b"\n")


def release_tag(html, expected):
    parser = VersionMeta()
    parser.feed(html.decode("utf-8"))
    parser.close()
    if len(parser.versions) != 1:
        raise SystemExit("Expected one version meta tag in the head of index.html")
    version = parser.versions[0]
    if not re.fullmatch(rf"{NUMBER}\.{NUMBER}\.{NUMBER}", version):
        raise SystemExit("Expected a numeric X.Y.Z version in index.html")
    tag = "v" + version
    if expected is not None and expected != tag:
        raise SystemExit(f"Tag {expected!r} does not match index.html ({tag})")
    return tag


def write_zip(path, inputs):
    with zipfile.ZipFile(path, "x", compression=zipfile.ZIP_STORED, allowZip64=False) as z:
        for name in FILES:
            info = zipfile.ZipInfo(name, STAMP)
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            info.compress_type = zipfile.ZIP_STORED
            z.writestr(info, inputs[name])
    with zipfile.ZipFile(path) as z:
        if tuple(z.namelist()) != FILES or z.testzip() is not None:
            raise SystemExit("Offline package manifest or CRC verification failed")
        for entry in z.infolist():
            if (entry.date_time != STAMP or entry.compress_type != zipfile.ZIP_STORED
                    or z.read(entry) != inputs[entry.filename]):
                raise SystemExit("Unexpected ZIP entry: " + entry.filename)


def main():
    cli = argparse.ArgumentParser(description="Package Express Bay for offline play")
    cli.add_argument("tag", nargs="?", help="Expected Git release tag, e.g. v1.6.1")
    args = cli.parse_args()
    inputs = {name: read_input(name) for name in FILES}
    tag = release_tag(inputs["index.html"], args.tag)
    out = ROOT / "dist"
    if out.is_symlink():
        raise SystemExit("dist must not be a symbolic link")
    out.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=out) as temp:
        archive = Path(temp) / f"express-bay-play-{tag}.zip"
        write_zip(archive, inputs)
        digest = hashlib.sha256(archive.read_bytes()).hexdigest()
        checksum = archive.with_suffix(".zip.sha256")
        checksum.write_bytes(f"{digest}  {archive.name}\n".encode("ascii"))
        for file in (archive, checksum):
            file.replace(out / file.name)
    print(f"{digest}  {archive.name}")


if __name__ == "__main__":
    main()
