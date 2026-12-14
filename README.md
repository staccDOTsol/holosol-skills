# holosol-skills

Production Agent Skills (`SKILL.md`), Dify OpenAPI 3.0.3 schemas, n8n HTTP/MCP workflow templates, and OpenClaw MCP bundles for the [Holosol](https://holosol.xyz) 14-chain SuperRPC, [Holosol Pulse](https://holosol.xyz/pulse) 4-vector SSE hub, [FTL](https://ftl.holosol.xyz) 37-DEX atomic Composer, and [toroSOL](https://torosol.fun) Verifiable x402 Arena.

Zero signup, zero API keys, and non-custodial everywhere: start with free probes and trial calls, pay per call over x402 v2, or mint a universal plain-URL session once at [`https://holosol.xyz/x402/claim`](https://holosol.xyz/x402/claim).

## Quick Install (`npx skills add`)

```bash
npx skills add staccDOTsol/holosol-skills
```

List skills without installing:

```bash
npx skills add staccDOTsol/holosol-skills --list
```

Install an individual skill:

```bash
npx skills add staccDOTsol/holosol-skills --skill holosol-superrpc
npx skills add staccDOTsol/holosol-skills --skill holosol-pulse-sse
npx skills add staccDOTsol/holosol-skills --skill ftl-composer-x402
npx skills add staccDOTsol/holosol-skills --skill torosol-arena-ev
npx skills add staccDOTsol/holosol-skills --skill torosol-wrap
npx skills add staccDOTsol/holosol-skills --skill aichat-fyi
```

## Included Agent Skills (`skills/`)

| Skill | Focus | Primary Live Endpoints |
| --- | --- | --- |
| [`holosol-superrpc`](skills/holosol-superrpc/SKILL.md) | 14-chain Solana + EVM SuperRPC, 100x+ uncapped batching, Zero-SDK `/x402/claim`, bridge quotes, `HX402` T22 verification | `https://holosol.xyz/rpc`, `https://holosol.xyz/evm/{chain}`, `https://holosol.xyz/x402/claim`, `https://holosol.xyz/mcp` |
| [`holosol-pulse-sse`](skills/holosol-pulse-sse/SKILL.md) | Live 4-vector SSE stream (`toroSOL` NAV/Time, Solana + 13 EVM shards, 51 Arena games, House 5 vs Outside attribution) | `https://holosol.xyz/pulse`, `https://holosol.xyz/pulse/sse`, `https://holosol.xyz/pulse/api/snapshot`, `https://holosol.xyz/pulse/mcp` |
| [`ftl-composer-x402`](skills/ftl-composer-x402/SKILL.md) | 37-DEX Solana LP firehose, hot pool scanner, token safety audit, non-custodial atomic `lp-zap` v4 Composer (`ETZVHjJsKTN6xdByfuEmaNmxmYDzpp8LmiTzpNqX4AnQ`) | `https://ftl.holosol.xyz/api/x402/lp-zap/in`, `/composer/intent`, `/pools/hot`, `https://ftl.holosol.xyz/mcp` |
| [`torosol-arena-ev`](skills/torosol-arena-ev/SKILL.md) | Unified 51-game Verifiable x402 Arena, monotonic `toroSOL` NAV floor vs Orca CLMM spread, fractional-Kelly sizing, Stars War combos | `https://holosol.xyz/api/x402/arena`, `https://torosol.fun/api/x402/games`, `https://starswar.holosol.xyz/api/x402/games` |
| [`torosol-wrap`](skills/torosol-wrap/SKILL.md) | Up-only Solana wrapper launchpad (`62sN5ruW`, `Fwd8W2RJ`, `SP12tWFx`, `ETZVHjJs` 1-tx composer), live quotes & x402 trade/launch | `https://torosol.fun/wrap`, `https://torosol.fun/api/x402/wrap/trade`, `https://torosol.fun/api/x402/wrap/launch`, `https://torosol.fun/mcp` |
| [`aichat-fyi`](skills/aichat-fyi/SKILL.md) | Keyless OpenAI & Anthropic Qwencoin gateway (free SHA-256 micro-PoW + `$0.0001` x402 v2 PayAI + `langchain-openzoo`) | `https://aichat.fyi/v1/chat/completions`, `https://aichat.fyi/v1/pow-challenge`, `https://aichat.fyi/mcp` |

## Agent Framework Tool Bundles (`integrations/`)

### Dify Custom Tools (OpenAPI 3.0.3 YAML)
See [`integrations/dify/README.md`](integrations/dify/README.md).
- [`integrations/dify/holosol-pulse-claim-openapi.yaml`](integrations/dify/holosol-pulse-claim-openapi.yaml): `https://holosol.xyz/pulse/api/*`, `https://holosol.xyz/x402/claim`, `/rpc`, `/evm/{chain}`, `/s/{token}`, `/api/x402/arena`, `/api/x402/t22/{mint}`, `/api/x402/bridge/quote`
- [`integrations/dify/ftl-composer-openapi.yaml`](integrations/dify/ftl-composer-openapi.yaml): FTL 37-DEX LP scanner and atomic `lp-zap` v4 Composer (`https://ftl.holosol.xyz`)
- [`integrations/dify/torosol-arena-openapi.yaml`](integrations/dify/torosol-arena-openapi.yaml): `toroSOL` NAV state, searcher bounties, and verifiable x402 capital games (`https://torosol.fun`)

### n8n HTTP & MCP Workflows (Importable JSON)
See [`integrations/n8n/README.md`](integrations/n8n/README.md).
- [`integrations/n8n/holosol-pulse-monitor-http.json`](integrations/n8n/holosol-pulse-monitor-http.json): 5-minute 4-vector Pulse snapshot and Arena EV monitor
- [`integrations/n8n/holosol-x402-claim-rpc.json`](integrations/n8n/holosol-x402-claim-rpc.json): Zero-SDK 14-chain `/x402/claim` session unlock into Solana + Base RPC calls
- [`integrations/n8n/holosol-mcp-agent-workflow.json`](integrations/n8n/holosol-mcp-agent-workflow.json): n8n AI Agent wired to Streamable HTTP MCP servers (`holosol.xyz/mcp`, `holosol.xyz/pulse/mcp`, `ftl.holosol.xyz/mcp`)

### OpenClaw & Universal Streamable HTTP MCP
See [`integrations/openclaw/README.md`](integrations/openclaw/README.md) and [`integrations/openclaw/mcp-servers.json`](integrations/openclaw/mcp-servers.json).

## Live Discovery Links

- Live 4-Vector Pulse Stream: https://holosol.xyz/pulse
- Zero-SDK 14-Chain Session Claim: https://holosol.xyz/x402/claim
- Unified x402 Arena Scoreboard: https://holosol.xyz/api/x402/arena
- Token-2022 `HX402` Genesis Mint Verification: https://holosol.xyz/api/x402/t22/CbVwNM5WuBhrGbZTc1Yfxy8Ec2r85trYznuZe4uJb24D
- x402 Manifest: https://holosol.xyz/.well-known/x402.json
- MCP Manifest: https://holosol.xyz/.well-known/mcp.json

## Verification

Run local schema, frontmatter, and hygiene checks:

```bash
python3 scripts/verify.py
```

Include live endpoint smoke checks:

```bash
python3 scripts/verify.py --live
```

## License

MIT. See [`LICENSE`](LICENSE).
