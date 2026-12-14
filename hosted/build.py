"""Reproduce the two public client archives offline. No server checkout needed."""
import argparse
import hashlib
import io
import json
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_STORED

ROOT = Path(__file__).resolve().parent
PLUGIN = ROOT / "plugin"
SLUG = "anodhas-business-hub"
SKILL = f"skills/{SLUG}/"
VERSION = "0.1.25"
SERVER = "https://anodhas.com/business-hub/mcp"
GUIDES = (
    "accounts advanced cash cashplan catalog core discount documents exports "
    "logistics orders owner price purchase reminders scenarios suppliers tools "
    "warehouse workflows"
).split()


def sources():
    names = ["mcp.json", "plugin.json", SKILL + "SKILL.md",
             SKILL + "references/catalog.json"]
    names.extend(SKILL + f"references/{guide}.md" for guide in GUIDES)
    entries = {}
    for name in names:
        path = PLUGIN / name
        if path.resolve(strict=True) != path or not path.is_file():
            raise ValueError(f"Expected a regular file: {name}")
        data = path.read_bytes()
        data.decode("utf-8")
        entries[name] = data
    plugin = json.loads(entries["plugin.json"])
    mcp = json.loads(entries["mcp.json"])
    catalog = json.loads(entries[SKILL + "references/catalog.json"])
    if (plugin["name"] != SLUG or plugin["version"] != VERSION
            or catalog["version"] != VERSION or catalog["server"] != SERVER
            or plugin["extensions"]["com.openai"]["onboardingSkill"] != "./" + SKILL + "SKILL.md"
            or mcp["mcpServers"] != {SLUG: {"type": "streamable-http", "url": SERVER}}):
        raise ValueError("Inconsistent plugin, skill or MCP configuration")
    routed = {tool for route in catalog["routes"].values() for tool in route["tools"]}
    if (set(catalog["tools"]) != routed | {"crm_select_project", "crm_create_training_project"}
            or set(catalog["prompts"]) != set(catalog["routes"]) | {"crm_workflow"}
            or (len(catalog["tools"]), len(catalog["prompts"])) != (69, 18)):
        raise ValueError("Unexpected tool or prompt catalog")
    return entries


def archive(entries):
    buf = io.BytesIO()
    with ZipFile(buf, "w") as out:
        for name, data in sorted(entries.items()):
            info = ZipInfo(name, (2026, 12, 14, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            out.writestr(info, data, compress_type=ZIP_STORED)
    return buf.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Compare without writing files")
    args = parser.parse_args()
    plugin = sources()
    skill = {name[len("skills/"):]: data for name, data in plugin.items()
             if name.startswith(SKILL)}
    outputs = {f"{SLUG}-{kind}-{VERSION}.zip": archive(entries)
               for kind, entries in (("chatgpt", plugin), ("skill", skill))}
    hashes = {name: hashlib.sha256(data).hexdigest() for name, data in outputs.items()}
    if args.check:
        expected = "".join(f"{digest}  {name}\n" for name, digest in hashes.items())
        if expected != (ROOT / "SHA256SUMS").read_text(encoding="utf-8"):
            raise SystemExit("Rebuilt archives differ from SHA256SUMS")
        task = (ROOT / "connect.txt").read_text(encoding="utf-8")
        for name, data in outputs.items():
            if (ROOT / name).read_bytes() != data or hashes[name] not in task:
                raise SystemExit(f"Archive or connection instructions differ: {name}")
    else:
        for name, data in outputs.items():
            dest = ROOT / name
            if dest.is_symlink():
                raise SystemExit(f"Refusing symlink: {name}")
            dest.write_bytes(data)
    for name, digest in hashes.items():
        print(f"{digest}  {name}")


if __name__ == "__main__":
    main()
