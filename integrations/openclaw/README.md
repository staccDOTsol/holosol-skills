# OpenClaw & Agent Skills Setup

All four skills in `skills/` follow the standard `SKILL.md` frontmatter specification used by `npx skills add`, OpenClaw, Claude Code, Codex, Cursor, Windsurf, and Antigravity.

## Install All 4 Skills

```bash
npx skills add staccDOTsol/holosol-skills
```

Or install a single skill:

```bash
npx skills add staccDOTsol/holosol-skills --skill holosol-superrpc
npx skills add staccDOTsol/holosol-skills --skill holosol-pulse-sse
npx skills add staccDOTsol/holosol-skills --skill ftl-composer-x402
npx skills add staccDOTsol/holosol-skills --skill torosol-arena-ev
```

## Manual OpenClaw Workspace Install

Copy the `skills/` folders into your OpenClaw workspace (`~/.openclaw/workspace/skills/` or `<project>/skills/`):

```bash
git clone --depth 1 https://github.com/staccDOTsol/holosol-skills.git /tmp/holosol-skills
cp -R /tmp/holosol-skills/skills/* ~/.openclaw/workspace/skills/
```

## Streamable HTTP MCP Config

Merge `integrations/openclaw/mcp-servers.json` into your MCP client configuration to expose all 5 live Streamable HTTP MCP servers (`holosol.xyz/mcp`, `holosol.xyz/pulse/mcp`, `ftl.holosol.xyz/mcp`, `torosol.fun/mcp`, `starswar.holosol.xyz/mcp`) with zero signup and zero API keys.
