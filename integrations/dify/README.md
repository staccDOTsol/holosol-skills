# Dify OpenAPI 3.0.3 Custom Tool Bundles

Import any YAML schema below directly into Dify (**Tools > Custom > Create Custom Tool > Import from URL** or paste the raw YAML):

| File | Base Server | Included Operations |
| --- | --- | --- |
| `holosol-pulse-claim-openapi.yaml` | `https://holosol.xyz` | Pulse 4-vector snapshot/health/discovered, metered Pulse alpha & players, Zero-SDK `/x402/claim` GET/POST, Solana `/rpc`, 13-chain `/evm/{chain}`, session `/s/{token}`, Arena scoreboard & Kelly allocator, Token-2022 `HX402` verifier, cross-chain bridge quote, dynamic pricing |
| `ftl-composer-openapi.yaml` | `https://ftl.holosol.xyz` | 37-DEX LP status/venues, `lp-zap` v4 health, hot pool scanner, atomic `lp-zap/in`, natural-language `composer/intent`, atomic 37-DEX swap, Kelly LP sizing |
| `torosol-arena-openapi.yaml` | `https://torosol.fun` | Live `toroSOL` NAV floor state, searcher bounties, verifiable games scoreboard, `floor-arb`, `clmm-range`, `kelly-allocator`, `starswar-lst-pot` |

## Authentication Setup (Zero-SDK Session)

Free read probes, `/pulse/api/snapshot`, `/x402/claim`, `/api/x402/arena`, and initial trial calls work with **Authentication Type: None**.

For sustained metered queries or uncapped 100x+ RPC batches:
1. Call `getClaimInstructions` (`GET https://holosol.xyz/x402/claim`) to view live treasury addresses.
2. Fund on any of the 14 chains (native gas or USDC/USDT/USDG) and call `claimHolosolSession` (`POST https://holosol.xyz/x402/claim`) with `chain` + `txSig` (Solana) or `txHash` (EVM).
3. In Dify Custom Tool settings, choose **Authentication Type: API Key**, **Auth Type: Custom**, **Header Name: `X-Holosol-Session`**, and paste your `hs_...` token. One token unlocks all three Dify bundles.
