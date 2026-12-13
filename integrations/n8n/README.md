# n8n HTTP & MCP Workflow Bundles

Import any JSON workflow directly into n8n (**Workflows > Add Workflow > Import from File** or **Import from URL**):

| Workflow JSON | Type | Endpoints Used |
| --- | --- | --- |
| `holosol-pulse-monitor-http.json` | Scheduled & Manual HTTP | `GET https://holosol.xyz/pulse/api/snapshot`, `GET https://holosol.xyz/api/x402/arena`, `GET https://holosol.xyz/x402/claim` |
| `holosol-x402-claim-rpc.json` | Zero-SDK Session Unlock HTTP | `GET https://holosol.xyz/x402/claim`, `POST https://holosol.xyz/x402/claim`, `POST https://holosol.xyz/s/{token}`, `POST https://holosol.xyz/s/{token}/evm/base` |
| `holosol-mcp-agent-workflow.json` | AI Agent + Streamable HTTP MCP | `https://holosol.xyz/mcp`, `https://holosol.xyz/pulse/mcp`, `https://ftl.holosol.xyz/mcp` |

## Setup Notes

1. `holosol-pulse-monitor-http.json` runs immediately with zero credentials. Attach your Slack, Discord, Telegram, or Webhook node to the true branch of **High EV or Outside Signal?**.
2. For `holosol-x402-claim-rpc.json`, set `HOLOSOL_CLAIM_TX_SIG` in your n8n environment (or edit the **Prepare Claim Payload** node with a confirmed Solana `txSig` or EVM `chain` + `txHash`).
3. For `holosol-mcp-agent-workflow.json`, connect your preferred chat model node (OpenAI, Anthropic, Gemini, Ollama) to the `ai_languageModel` input on **Holosol Operations Agent**. All three Streamable HTTP MCP endpoints work out of the box with zero API keys.
