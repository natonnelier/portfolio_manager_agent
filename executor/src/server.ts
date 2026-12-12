/**
 * HTTP entry point. POST /intents takes a RebalanceIntent and returns an
 * ExecutionReport. Execution itself (quotes -> UserOp -> bundler) is not built yet:
 * valid intents are answered with 501 and a "rejected" report.
 */
import { createServer, type IncomingMessage, type ServerResponse } from "node:http";
import { loadConfig } from "./config.js";
import {
  intentSemanticErrors,
  validateIntent,
  type ExecutionReport,
} from "./schemas.js";

async function readJson(req: IncomingMessage): Promise<unknown> {
  const chunks: Buffer[] = [];
  for await (const chunk of req) chunks.push(chunk as Buffer);
  return JSON.parse(Buffer.concat(chunks).toString("utf8"));
}

function send(res: ServerResponse, status: number, body: unknown): void {
  res.writeHead(status, { "content-type": "application/json" });
  res.end(JSON.stringify(body));
}

export async function handle(req: IncomingMessage, res: ServerResponse): Promise<void> {
  if (req.method === "GET" && req.url === "/health") {
    return send(res, 200, { status: "ok" });
  }
  if (req.method === "POST" && req.url === "/intents") {
    let body: unknown;
    try {
      body = await readJson(req);
    } catch {
      return send(res, 400, { error: "invalid JSON" });
    }
    if (!validateIntent(body)) {
      return send(res, 422, { error: "schema validation failed", details: validateIntent.errors });
    }
    const semantic = intentSemanticErrors(body);
    if (semantic.length > 0) {
      return send(res, 422, { error: "semantic validation failed", details: semantic });
    }
    // TODO(phase-4): quotes (0x / xStocks) -> batched calls -> UserOp -> bundler.
    const report: ExecutionReport = {
      intent_id: body.intent_id,
      status: "rejected",
      reason: "execution not implemented yet",
      fills: [],
      realized_weights: [],
    };
    return send(res, 501, report);
  }
  send(res, 404, { error: "not found" });
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const { port } = loadConfig();
  createServer((req, res) => void handle(req, res)).listen(port, () => {
    console.log(`executor listening on :${port}`);
  });
}
