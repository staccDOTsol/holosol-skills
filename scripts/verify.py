#!/usr/bin/env python3
"""Validate holosol-skills SKILL.md files, Dify OpenAPI YAML specs, n8n workflows, and optional live endpoints."""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.request
from pathlib import Path

try:
    import yaml
except ImportError:
    yaml = None

ROOT = Path(__file__).resolve().parent.parent
EXPECTED_SKILLS = [
    "holosol-superrpc",
    "holosol-pulse-sse",
    "ftl-composer-x402",
    "torosol-arena-ev",
    "torosol-wrap",
    "aichat-fyi",
    "gameception-games",
    "staccstake-fun",
    "dcssquared-b2b",
    "marchbreak-forensics",
    "tikpump-video",
    "wakinggames-zoo",
    "lping-fun",
    "staccgoldmine-fun",
    "noflowers-fyi",
    "surebets-fun",
    "starswar-holosol",
]
IPV4_RE = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")
ALLOWED_IPS = {"127.0.0.1", "0.0.0.0"}
SECRET_RE = re.compile(r"(?:BEGIN [A-Z ]*PRIVATE KEY|gh[pousr]_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9]{20,})")


def fail(msg: str) -> None:
    print(f"[FAIL] {msg}", file=sys.stderr)
    sys.exit(1)


def parse_frontmatter(text: str) -> dict[str, object]:
    if not text.startswith("---\n"):
        fail("SKILL.md missing opening YAML frontmatter delimiter")
    end = text.find("\n---\n", 4)
    if end == -1:
        fail("SKILL.md missing closing YAML frontmatter delimiter")
    raw = text[4:end]
    if yaml is not None:
        data = yaml.safe_load(raw)
        if not isinstance(data, dict):
            fail("SKILL.md frontmatter did not parse to a mapping")
        return data
    parsed: dict[str, object] = {}
    for line in raw.splitlines():
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            parsed[k.strip()] = v.strip().strip('"')
    return parsed


def check_hygiene(path: Path, text: str) -> None:
    rel = path.relative_to(ROOT)
    if "\u2014" in text or "\u2013" in text:
        fail(f"{rel}: contains em dash or en dash")
    if SECRET_RE.search(text):
        fail(f"{rel}: matches secret/private-key pattern")
    for ip in IPV4_RE.findall(text):
        if ip not in ALLOWED_IPS:
            fail(f"{rel}: contains non-loopback IPv4 '{ip}'")
    if path.suffix == ".md":
        in_code = False
        for idx, line in enumerate(text.splitlines(), 1):
            stripped = line.strip()
            if stripped.startswith("```"):
                in_code = not in_code
                continue
            if in_code or stripped == "---" or stripped.startswith("| ---"):
                continue
            # Check for prose double-hyphens outside CLI flags inside backticks
            cleaned = re.sub(r"`[^`]*`", "", line)
            if "--" in cleaned:
                fail(f"{rel}:{idx}: prose contains double hyphen '--': {line}")


def verify_skills() -> None:
    for name in EXPECTED_SKILLS:
        p = ROOT / "skills" / name / "SKILL.md"
        if not p.is_file():
            fail(f"Missing skill file: {p}")
        text = p.read_text(encoding="utf-8")
        check_hygiene(p, text)
        fm = parse_frontmatter(text)
        if fm.get("name") != name:
            fail(f"{p}: frontmatter name '{fm.get('name')}' != '{name}'")
        desc = fm.get("description")
        if not isinstance(desc, str) or len(desc) < 40:
            fail(f"{p}: frontmatter description too short")
        print(f"[OK] skill/{name} (frontmatter + hygiene valid)")


def load_yaml_file(path: Path) -> object:
    if yaml is not None:
        return yaml.safe_load(path.read_text(encoding="utf-8"))
    if shutil.which("ruby"):
        proc = subprocess.run(
            ["ruby", "-ryaml", "-rjson", "-e", "puts JSON.generate(YAML.load_file(ARGV[0]))", str(path)],
            capture_output=True,
            text=True,
            check=False,
        )
        if proc.returncode != 0:
            fail(f"{path.name}: YAML parse error via ruby: {proc.stderr.strip()}")
        return json.loads(proc.stdout)
    fail("Install PyYAML (`pip install pyyaml`) or Ruby to parse OpenAPI YAML files")


def verify_dify() -> None:
    dify_dir = ROOT / "integrations" / "dify"
    yaml_files = sorted(dify_dir.glob("*.yaml"))
    if not yaml_files:
        fail("No Dify OpenAPI YAML files found")
    for yf in yaml_files:
        text = yf.read_text(encoding="utf-8")
        check_hygiene(yf, text)
        doc = load_yaml_file(yf)
        if not isinstance(doc, dict):
            fail(f"{yf.name}: did not parse to mapping")
        if not str(doc.get("openapi", "")).startswith("3.0."):
            fail(f"{yf.name}: expected OpenAPI 3.0.x for Dify compatibility")
        servers = doc.get("servers")
        if not isinstance(servers, list) or not servers or not servers[0].get("url", "").startswith("https://"):
            fail(f"{yf.name}: missing https server url")
        paths = doc.get("paths")
        if not isinstance(paths, dict) or not paths:
            fail(f"{yf.name}: missing paths")
        op_ids: set[str] = set()
        for pth, methods in paths.items():
            for method, spec in methods.items():
                if method.lower() not in {"get", "post", "put", "delete", "patch"}:
                    continue
                op_id = spec.get("operationId")
                if not op_id:
                    fail(f"{yf.name}: {method.upper()} {pth} missing operationId")
                if op_id in op_ids:
                    fail(f"{yf.name}: duplicate operationId '{op_id}'")
                op_ids.add(op_id)
        print(f"[OK] dify/{yf.name} ({len(paths)} paths, {len(op_ids)} unique operationIds)")


def verify_n8n() -> None:
    n8n_dir = ROOT / "integrations" / "n8n"
    json_files = sorted(n8n_dir.glob("*.json"))
    if not json_files:
        fail("No n8n workflow JSON files found")
    for jf in json_files:
        text = jf.read_text(encoding="utf-8")
        check_hygiene(jf, text)
        wf = json.loads(text)
        for req_key in ("name", "nodes", "connections", "settings"):
            if req_key not in wf:
                fail(f"{jf.name}: missing top-level key '{req_key}'")
        names = {n["name"] for n in wf["nodes"]}
        for n in wf["nodes"]:
            for k in ("id", "name", "type", "typeVersion", "position", "parameters"):
                if k not in n:
                    fail(f"{jf.name}: node '{n.get('name')}' missing '{k}'")
        for src, outputs in wf["connections"].items():
            if src not in names:
                fail(f"{jf.name}: connection source '{src}' not in nodes")
            for groups in outputs.values():
                for group in groups:
                    for edge in group:
                        if edge["node"] not in names:
                            fail(f"{jf.name}: connection target '{edge['node']}' not in nodes")
        print(f"[OK] n8n/{jf.name} ({len(wf['nodes'])} nodes, valid graph)")


def verify_openclaw_and_docs() -> None:
    mcp_cfg = ROOT / "integrations" / "openclaw" / "mcp-servers.json"
    text = mcp_cfg.read_text(encoding="utf-8")
    check_hygiene(mcp_cfg, text)
    data = json.loads(text)
    servers = data.get("mcpServers", {})
    if len(servers) < 4:
        fail("openclaw/mcp-servers.json expected at least 4 MCP servers")
    print(f"[OK] openclaw/mcp-servers.json ({len(servers)} MCP servers)")

    for md in sorted(ROOT.rglob("*.md")):
        check_hygiene(md, md.read_text(encoding="utf-8"))
    print("[OK] all markdown hygiene checks passed")


def verify_live() -> None:
    ua = os.environ.get("HOLOSOL_VERIFY_UA", "holosol-skills-verify/1.0")
    headers = {"User-Agent": ua, "Accept": "application/json"}
    checks = [
        ("GET", "https://holosol.xyz/pulse/api/health", None),
        ("GET", "https://holosol.xyz/pulse/api/snapshot", None),
        ("GET", "https://holosol.xyz/x402/claim", None),
        ("GET", "https://holosol.xyz/api/x402/arena", None),
        ("GET", "https://holosol.xyz/api/x402/t22/CbVwNM5WuBhrGbZTc1Yfxy8Ec2r85trYznuZe4uJb24D", None),
        ("GET", "https://ftl.holosol.xyz/api/composer/health", None),
        ("GET", "https://torosol.fun/api/x402/games", None),
        (
            "POST",
            "https://holosol.xyz/mcp",
            json.dumps({"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {}}).encode(),
        ),
        (
            "POST",
            "https://holosol.xyz/pulse/mcp",
            json.dumps({"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {}}).encode(),
        ),
    ]
    for method, url, body in checks:
        req_headers = dict(headers)
        if body is not None:
            req_headers["Content-Type"] = "application/json"
            req_headers["Accept"] = "application/json, text/event-stream"
        req = urllib.request.Request(url, data=body, headers=req_headers, method=method)
        with urllib.request.urlopen(req, timeout=15) as resp:
            if resp.status != 200:
                fail(f"Live check {method} {url} returned HTTP {resp.status}")
            payload = json.loads(resp.read().decode())
            if not isinstance(payload, dict):
                fail(f"Live check {method} {url} did not return JSON object")
        print(f"[OK] LIVE {method} {url} -> HTTP 200")


def main() -> None:
    parser = argparse.ArgumentParser(description="Verify holosol-skills repository artifacts")
    parser.add_argument("--live", action="store_true", help="Also verify live Holosol/Pulse/FTL/toroSOL endpoints")
    args = parser.parse_args()

    verify_skills()
    verify_dify()
    verify_n8n()
    verify_openclaw_and_docs()
    if args.live:
        verify_live()
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
