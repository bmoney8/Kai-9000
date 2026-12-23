"""Regression probe for the native desktop distribution target list.

Run from the repository root: python3 scripts/test_desktop_distribution_targets.py
"""

from pathlib import Path
import re

build = Path("composeApp/build.gradle.kts").read_text()
docs = Path("docs/desktop-release-smoketest.md").read_text()

match = re.search(
    r"targetFormats\((?P<formats>.*?)\)",
    build,
    flags=re.DOTALL,
)
assert match, "The Compose desktop native distribution target list is missing."
formats = set(re.findall(r"TargetFormat\.([A-Za-z]+)", match.group("formats")))
expected = {"Dmg", "Msi", "Deb", "Rpm", "AppImage"}
assert formats == expected, f"Expected native targets {sorted(expected)}, found {sorted(formats)}"

assert "DEB, RPM, and AppImage for Linux" in docs, (
    "Desktop release documentation must describe all native Linux artifacts."
)
