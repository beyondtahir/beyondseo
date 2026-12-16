"""Build the full skill, script-free Work downloads and checksums in a new directory."""

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from build_skill import build, write_zip  # noqa: E402
from validate_skill import validate  # noqa: E402

WORK = "skills/beyondseo-work/"
# Do not ship unreviewed files from a working copy, even in the plugin subdirectory.
PLUGIN_FILES = (
    "plugin.json",
    ".minimax-plugin/plugin.json",
    ".claude-plugin/plugin.json",
    "LICENSE",
    WORK + "SKILL.md",
    WORK + "references/posting-sites.md",
)


def work_files(root, version):
    plugin = root / "plugins/beyondseo"
    files = {}
    for name in PLUGIN_FILES:
        path = plugin / name
        if path.resolve() != path or not path.is_file():
            raise ValueError(f"Missing or symlinked plugin file: {name}")
        files[name] = path.read_bytes()
    for name in PLUGIN_FILES:
        if name.endswith("plugin.json"):
            data = json.loads(files[name])
            if data["version"] != version or data["name"] != "beyondseo":
                raise ValueError(f"Plugin name or version mismatch in {name}")
    skill = files[WORK + "SKILL.md"].decode("utf-8")
    front, _, body = skill.partition("\n---\n")
    if (
        not front.startswith("---\nname: beyondseo-work\n")
        or not re.search(r"^description: .{1,200}$", front, re.M)
        or f'  version: "{version}"' not in front.splitlines()
        or not body.strip()
    ):
        raise ValueError("Check Work skill metadata, version and instructions.")
    if files["LICENSE"] != (root / "LICENSE").read_bytes():
        raise ValueError("Refresh the plugin license from LICENSE.")
    catalog = (root / "docs/backlink-source-catalog.md").read_text(encoding="utf-8")
    if (
        not files[WORK + "references/posting-sites.md"]
        .decode("utf-8")
        .endswith(catalog[catalog.index("| Website |") :])
    ):
        raise ValueError("Refresh the Work reference table from docs/backlink-source-catalog.md.")
    return files


def build_release(output):
    output = output.expanduser().resolve()
    if output.is_relative_to(ROOT):
        raise ValueError("Keep downloads outside the repository.")
    version = validate(ROOT)["version"]
    files = work_files(ROOT, version)
    output.mkdir(parents=True, exist_ok=False)
    full = output / "beyondseo-skill.zip"
    build(ROOT, full)
    (output / "beyondseo.skill").write_bytes(full.read_bytes())
    write_zip(output / "beyondseo-plugin.zip", files)
    skill = {k.removeprefix("skills/"): v for k, v in files.items() if k.startswith(WORK)}
    skill["beyondseo-work/LICENSE"] = files["LICENSE"]
    write_zip(output / "beyondseo-work.zip", skill)
    # One attachment for hosts without a skill registry. Keep the reference inline.
    (output / "beyondseo-work.md").write_bytes(
        files[WORK + "SKILL.md"]
        + b"\n"
        + files[WORK + "references/posting-sites.md"]
        + b"\n## License\n\n"
        + files["LICENSE"]
    )
    checks = [
        f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.name}\n"
        for path in sorted(output.iterdir())
        if path.suffix != ".sha256"
    ]
    (output / "SHA256SUMS").write_text("".join(checks), encoding="utf-8", newline="\n")
    return version


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    try:
        print(f"Built BeyondSEO {build_release(args.out)} in {args.out}")
    except (OSError, ValueError) as error:
        parser.exit(2, f"Release build stopped: {error}\n")
