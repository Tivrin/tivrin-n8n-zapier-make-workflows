#!/usr/bin/env python3
"""Validate all n8n, Make.com, Activepieces, Pipedream, and Zapier workflow templates."""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SECRET_PATTERNS = [
    re.compile(r"xox[baprs]-[A-Za-z0-9-]{10,}"),
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"sk-[A-Za-z0-9]{20,}"),
    re.compile(r"https://discord\.com/api/webhooks/\d+/[A-Za-z0-9_-]+"),
    re.compile(r"https://hooks\.slack\.com/services/T[A-Z0-9]+/B[A-Z0-9]+/[A-Za-z0-9]+"),
]


def check_text_hygiene(path: Path, text: str) -> None:
    assert "?utm_" not in text and "&utm_" not in text, f"Tracking query param found in {path}"
    for pat in SECRET_PATTERNS:
        assert not pat.search(text), f"Hardcoded secret/webhook found in {path}"


def validate_n8n(path: Path, data: dict) -> None:
    for key in ("name", "nodes", "connections", "active", "settings"):
        assert key in data, f"{path}: missing required n8n key '{key}'"
    assert isinstance(data["nodes"], list) and len(data["nodes"]) >= 2, f"{path}: need >= 2 nodes"
    node_names = set()
    node_ids = set()
    for node in data["nodes"]:
        for k in ("id", "name", "type", "typeVersion", "position", "parameters"):
            assert k in node, f"{path}: node missing '{k}'"
        assert node["name"] not in node_names, f"{path}: duplicate node name {node['name']}"
        assert node["id"] not in node_ids, f"{path}: duplicate node id {node['id']}"
        node_names.add(node["name"])
        node_ids.add(node["id"])
        assert isinstance(node["position"], list) and len(node["position"]) == 2

    for src, targets in data["connections"].items():
        assert src in node_names, f"{path}: connection source '{src}' not in nodes"
        for branch_list in targets.get("main", []):
            for edge in branch_list:
                assert edge["node"] in node_names, f"{path}: connection target '{edge['node']}' not in nodes"


def validate_make(path: Path, data: dict) -> None:
    for key in ("name", "flow", "metadata"):
        assert key in data, f"{path}: missing Make.com key '{key}'"
    assert isinstance(data["flow"], list) and len(data["flow"]) >= 2
    for mod in data["flow"]:
        for k in ("id", "module", "version", "mapper"):
            assert k in mod, f"{path}: module missing '{k}'"


def validate_activepieces(path: Path, data: dict) -> None:
    for key in ("name", "description", "pieces", "template"):
        assert key in data, f"{path}: missing Activepieces key '{key}'"
    trig = data["template"].get("trigger")
    assert isinstance(trig, dict) and trig.get("type") == "PIECE_TRIGGER"
    assert isinstance(trig.get("nextAction"), dict)


def validate_pipedream(path: Path, data: dict) -> None:
    assert data.get("platform") == "pipedream"
    assert isinstance(data.get("steps"), list) and len(data["steps"]) >= 1
    comp = path.parent / data["steps"][0]["component"]
    assert comp.is_file(), f"{path}: referenced component {comp} missing"


def validate_zapier(path: Path, data: dict) -> None:
    assert data.get("platform") == "zapier"
    assert len(data.get("rss_feeds", {})) == 8, f"{path}: expected all 8 Tivrin RSS feeds"
    assert isinstance(data.get("steps"), list) and len(data["steps"]) >= 3


def main() -> None:
    json_files = sorted(p for p in ROOT.rglob("*.json") if ".git" not in p.parts)
    assert len(json_files) >= 10, f"Expected >= 10 JSON files, found {len(json_files)}"

    counts = {"n8n": 0, "make": 0, "activepieces": 0, "pipedream": 0, "zapier": 0, "schemas": 0}
    for path in json_files:
        raw = path.read_text(encoding="utf-8")
        check_text_hygiene(path, raw)
        data = json.loads(raw)
        folder = path.parent.name
        if folder == "n8n":
            validate_n8n(path, data)
            counts["n8n"] += 1
        elif folder == "make":
            validate_make(path, data)
            counts["make"] += 1
        elif folder == "activepieces":
            validate_activepieces(path, data)
            counts["activepieces"] += 1
        elif folder == "pipedream":
            validate_pipedream(path, data)
            counts["pipedream"] += 1
        elif folder == "zapier":
            validate_zapier(path, data)
            counts["zapier"] += 1
        elif folder == "schemas":
            assert "$schema" in data
            counts["schemas"] += 1

    # Also check markdown & mjs hygiene
    for path in ROOT.rglob("*"):
        if path.is_file() and ".git" not in path.parts and path.suffix in {".md", ".mjs", ".yml"}:
            check_text_hygiene(path, path.read_text(encoding="utf-8"))

    assert counts["n8n"] >= 3
    assert counts["make"] >= 2
    assert counts["activepieces"] >= 1
    assert counts["pipedream"] >= 1
    assert counts["zapier"] >= 1
    print(f"OK: Validated {len(json_files)} JSON templates/schemas across all 5 automation platforms: {counts}")


if __name__ == "__main__":
    main()
