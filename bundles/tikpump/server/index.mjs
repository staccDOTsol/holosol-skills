#!/usr/bin/env node
// Minimal zero-dependency stdio <-> Streamable HTTP MCP bridge for Claude Desktop (.mcpb)
import readline from "node:readline";

const ENDPOINT = process.env.MCP_ENDPOINT || process.argv[2];
if (!ENDPOINT) {
  console.error("Missing MCP_ENDPOINT");
  process.exit(1);
}

const rl = readline.createInterface({ input: process.stdin, crlfDelay: Infinity });
rl.on("line", async (line) => {
  const trimmed = line.trim();
  if (!trimmed) return;
  let msg;
  try {
    msg = JSON.parse(trimmed);
  } catch {
    return;
  }
  try {
    const res = await fetch(ENDPOINT, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        Accept: "application/json, text/event-stream",
      },
      body: trimmed,
    });
    const text = await res.text();
    if (!text.trim()) return;
    if (res.headers.get("content-type")?.includes("text/event-stream")) {
      for (const l of text.split("\n")) {
        if (l.startsWith("data:")) {
          const payload = l.slice(5).trim();
          if (payload) process.stdout.write(payload + "\n");
        }
      }
    } else {
      process.stdout.write(text.trim() + "\n");
    }
  } catch (err) {
    if (msg && msg.id !== undefined) {
      process.stdout.write(
        JSON.stringify({
          jsonrpc: "2.0",
          id: msg.id,
          error: { code: -32603, message: String(err?.message || err) },
        }) + "\n",
      );
    }
  }
});
