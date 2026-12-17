<a href="https://fullstacc.fun"><img src="https://fullstacc.fun/hero.svg" alt="FullStacc Radio — Night Shift 24/7. Listen live." width="100%"></a>

▶ **[Listen live — FullStacc Radio 24/7](https://fullstacc.fun)** · [Embed the player](https://fullstacc.fun/embed) · [Stream URL](https://fullstacc.fun/stream)

---

# holosol-skills

Production Agent Skills (`SKILL.md`), Official MCP Registry `2025-12-11` manifests (`registry/mcp/`), Claude Desktop `.mcpb` bundles (`bundles/`), Dify OpenAPI 3.0.3 schemas, n8n HTTP/MCP workflow templates, and OpenClaw MCP configs covering the entire 16-domain live catalogue.

Zero signup and non-custodial everywhere: start with free probes, pay per call over x402 v2, or mint a universal prepaid session key via Stripe Card or USDC at [`https://holosol.xyz/pricing`](https://holosol.xyz/pricing) or [`https://holosol.xyz/x402/claim`](https://holosol.xyz/x402/claim).

## Quick Install (`npx skills add`)

```bash
npx skills add staccDOTsol/holosol-skills
```

List all 17 skills without installing:

```bash
npx skills add staccDOTsol/holosol-skills --list
```

## Included Agent Skills (`skills/`, 17 Skills Across All 16 Live Domains)

| Skill | Focus | Primary Live Endpoints |
| --- | --- | --- |
| [`holosol-superrpc`](skills/holosol-superrpc/SKILL.md) | 14-chain Solana + EVM SuperRPC, 100x+ batching, Zero-SDK `/x402/claim`, Stripe prepaid packs, `HX402` verifier | `https://holosol.xyz/rpc`, `https://rpc.holosol.xyz`, `https://holosol.xyz/pricing`, `https://holosol.xyz/mcp` |
| [`holosol-pulse-sse`](skills/holosol-pulse-sse/SKILL.md) | Live 4-vector SSE stream (`toroSOL` NAV/Time, Solana + 13 EVM shards, Arena games, attribution) | `https://holosol.xyz/pulse`, `https://holosol.xyz/pulse/sse`, `https://holosol.xyz/pulse/mcp` |
| [`ftl-composer-x402`](skills/ftl-composer-x402/SKILL.md) | 37-DEX Solana LP firehose, hot pool scanner, token safety audit, atomic `lp-zap` v4 Composer | `https://ftl.holosol.xyz/api/x402/lp-zap/in`, `/pools/hot`, `https://ftl.holosol.xyz/mcp` |
| [`torosol-arena-ev`](skills/torosol-arena-ev/SKILL.md) | Unified Verifiable x402 Arena, monotonic `toroSOL` NAV floor vs Orca CLMM spread, fractional-Kelly sizing | `https://holosol.xyz/api/x402/arena`, `https://torosol.fun/api/x402/games` |
| [`torosol-wrap`](skills/torosol-wrap/SKILL.md) | Up-only Solana wrapper launchpad (`62sN5ruW`, `Fwd8W2RJ`, `SP12tWFx`, `ETZVHjJs` 1-tx composer) | `https://torosol.fun/wrap`, `https://torosol.fun/api/x402/wrap/trade`, `https://torosol.fun/mcp` |
| [`aichat-fyi`](skills/aichat-fyi/SKILL.md) | Keyless OpenAI & Anthropic Qwencoin gateway (free micro-PoW, `$0.0001` x402 v2, prepaid `hs_*` keys) | `https://aichat.fyi/v1/chat/completions`, `https://aichat.fyi/pricing`, `https://aichat.fyi/mcp` |
| [`gameception-games`](skills/gameception-games/SKILL.md) | Games-Inside-Games verifiable meta-arena aggregating Wave 0, Qwencoin QWork/1, and Holosol combos | `https://gameception.games/api/x402/games`, `/api/x402/game/meta-allocator`, `https://gameception.games/mcp` |
| [`staccstake-fun`](skills/staccstake-fun/SKILL.md) | Unified `toroSOL` & `stacSOL` Sanctum `SP12tWFx` StakePool hub, 0% NAV mint Blinks, stake-carry EV | `https://staccstake.fun/api/x402/stake-carry`, `/actions.json`, `https://staccstake.fun/mcp` |
| [`dcssquared-b2b`](skills/dcssquared-b2b/SKILL.md) | Dunn Creative Services firewalled B2B systems, `242M keys/s` Metal GPU, `669` zero-sorry Lean 4 proofs | `https://dcssquared.com/api/catalog`, `/api/x402/audit-triage`, `https://dcssquared.com/mcp` |
| [`marchbreak-forensics`](skills/marchbreak-forensics/SKILL.md) | Verified Q1/April 2024 Solana mempool cutover forensic archive (Zenodo DOI `10.5281/zenodo.25105435`) | `https://marchbreak.fun/trace`, `/api/x402/evidence-query`, `https://marchbreak.fun/mcp` |
| [`tikpump-video`](skills/tikpump-video/SKILL.md) | Live 9:16 Solana launch & Crystal Plum R2 AI trend clip feed, velocity derivatives, launch Blinks | `https://tikpump.video/api/x402/trends-velocity`, `/api/x402/clip-card`, `https://tikpump.video/mcp` |
| [`wakinggames-zoo`](skills/wakinggames-zoo/SKILL.md) | 10-locus Mendelian phenotyped creature hatchery, D1 arena leaderboards, free eggs, `$0.01` x402 duels | `https://wakinggames.games/api/x402/duel`, `/api/x402/breed`, `https://wakinggames.games/mcp` |
| [`lping-fun`](skills/lping-fun/SKILL.md) | Solana Orca, Raydium, and Meteora DLMM net fee-APR scanner and 0.01% Gobbler migration arb | `https://lping.fun/api/x402/games`, `/api/x402/game/fee-gobbler`, `https://lping.fun/mcp` |
| [`staccgoldmine-fun`](skills/staccgoldmine-fun/SKILL.md) | Solana mainnet Kash L2 prediction-market skew EV, slippage-aware Kelly allocator, unsigned play txs | `https://staccgoldmine.fun/api/x402/games`, `/api/x402/game/ev-calc`, `https://staccgoldmine.fun/mcp` |
| [`noflowers-fyi`](skills/noflowers-fyi/SKILL.md) | Elysium EVM (`99901`) NOFLOWERS games, Hyperliquid x Montra carry, mYIELD vaults, NGU floor vaults | `https://noflowers.fyi/api/x402/games`, `/api/x402/game/carry-mixtape`, `https://noflowers.fyi/mcp` |
| [`surebets-fun`](skills/surebets-fun/SKILL.md) | Mathematical surebets scanner, deterministic Dutching stake splits, Solana `blender_binary` pm-AMM | `https://surebets.fun/api/x402/games`, `/api/x402/game/dutch-split`, `https://surebets.fun/mcp` |
| [`starswar-holosol`](skills/starswar-holosol/SKILL.md) | Solana mainnet Stars War FOMO3D snipe bids, early-key harmonic dividends, `toroSOL` dual-yield combos | `https://starswar.holosol.xyz/api/x402/games`, `/api/x402/game/buy-keys`, `https://starswar.holosol.xyz/mcp` |

## Official MCP Registry Manifests (`registry/mcp/`)

13 `io.github.staccDOTsol/*` manifests (plus `xyz.holosol/superrpc` and `xyz.holosol/ftl-composer` = **15 Official MCP Registry servers**) targeting schema `2025-12-11`:

- `aichat-fyi`, `lping-fun`, `noflowers-fyi`, `staccgoldmine`, `starswar-holosol`, `surebets-fun`, `torosol-wrap`
- `gameception-games`, `staccstake-fun`, `dcssquared`, `marchbreak-fun`, `tikpump-video`, `wakinggames-zoo`

## Desktop `.mcpb` Extension Bundles (`bundles/`, 8 Bundles)

Zero-dependency stdio-to-Streamable-HTTP `.mcpb` bundles ready for one-click Desktop MCP import:

- [`holosol-superrpc.mcpb`](bundles/holosol-superrpc.mcpb), [`ftl-composer.mcpb`](bundles/ftl-composer.mcpb), [`torosol-wrap.mcpb`](bundles/torosol-wrap.mcpb), [`aichat-fyi.mcpb`](bundles/aichat-fyi.mcpb)
- [`dcssquared.mcpb`](bundles/dcssquared.mcpb), [`gameception.mcpb`](bundles/gameception.mcpb), [`staccstake.mcpb`](bundles/staccstake.mcpb), [`tikpump.mcpb`](bundles/tikpump.mcpb)

## Agent Framework Tool Bundles (`integrations/`)

- **Dify Custom Tools (OpenAPI 3.0.3 YAML)**: [`integrations/dify/README.md`](integrations/dify/README.md)
- **n8n HTTP & MCP Workflows**: [`integrations/n8n/README.md`](integrations/n8n/README.md)
- **OpenClaw & Universal Streamable HTTP MCP (17 servers)**: [`integrations/openclaw/mcp-servers.json`](integrations/openclaw/mcp-servers.json)

## Verification

```bash
python3 scripts/verify.py
python3 scripts/verify.py --live
```
