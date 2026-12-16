"""Build the full skill, script-free Work downloads and checksums in a new directory."""

import argparse
import hashlib
import json
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from build_skill import build, write_zip  # noqa: E402
from validate_skill import validate  # noqa: E402

WORK = "skills/beyondseo-work/"
# Do not ship unreviewed files from a working copy, even in the plugin subdirectory.
PLUGIN_FILES = (
    "plugin.json",
    "README.md",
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


def full_plugin(files, source):
    """Wrap the same native skill for plugin pickers while staying within 200 entries."""
    manifests = {name: data for name, data in files.items() if name.endswith("plugin.json")}
    mini_path = ".minimax-plugin/plugin.json"
    mini = json.loads(manifests[mini_path])
    mini["skills"] = ["skills/beyondseo/SKILL.md"]
    manifests[mini_path] = json.dumps(mini, indent=2, ensure_ascii=False).encode()
    portable = json.loads(manifests["plugin.json"])
    portable["extensions"]["com.openai"]["interface"]["longDescription"] = (
        "Review public pages or supplied content, compare competitors and plan SEO improvements. "
        "Includes all BeyondSEO playbooks, the backlink library and the optional Python crawler "
        "and report tools. The assistant can review supplied evidence without running code."
    )
    manifests["plugin.json"] = json.dumps(portable, indent=2, ensure_ascii=False).encode()
    # Reserve space for the plugin README and manifests. Leave out Git-only
    # housekeeping, asset notes and the standalone installer's layout-specific receipt.
    omitted = {
        ".gitignore",
        "assets/README.md",
        "scripts/check_release.py",
        "beyondseo-install.json",
    }
    payload = {"README.md": files["README.md"]}
    for name, data in source.items():
        if name in omitted:
            continue
        if name == "playbooks/backlink-system/posting-sites.json":
            # MiniMax requires object roots for JSON documents, including data files.
            data = b'{"sites":' + data + b"}\n"
        payload["skills/beyondseo/" + name] = data
    return {**manifests, **payload}


def work_skill(files, source):
    """Keep the complete reference library available without any executable files."""
    payload = {
        name: data
        for name, data in source.items()
        if name.endswith((".md", ".csv", ".json"))
        and name not in {"SKILL.md", "beyondseo-install.json", "assets/README.md"}
    }
    payload["SKILL.md"] = files[WORK + "SKILL.md"]
    payload["LICENSE"] = files["LICENSE"]
    payload["references/posting-sites.md"] = files[WORK + "references/posting-sites.md"]
    return {"beyondseo-work/" + name: data for name, data in payload.items()}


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
    with zipfile.ZipFile(full) as archive:
        source = {n.removeprefix("beyondseo/"): archive.read(n) for n in archive.namelist()}
    write_zip(output / "beyondseo-plugin.zip", full_plugin(files, source))
    write_zip(output / "beyondseo-work.zip", work_skill(files, source))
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
