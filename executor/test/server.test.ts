import { readFileSync } from "node:fs";
import { createServer, type Server } from "node:http";
import type { AddressInfo } from "node:net";
import { afterAll, beforeAll, describe, expect, it } from "vitest";
import { handle } from "../src/server.js";

let server: Server;
let baseUrl: string;

beforeAll(async () => {
  server = createServer((req, res) => void handle(req, res));
  await new Promise<void>((resolve) => server.listen(0, resolve));
  baseUrl = `http://127.0.0.1:${(server.address() as AddressInfo).port}`;
});

afterAll(() => new Promise<void>((resolve) => server.close(() => resolve())));

const intent = readFileSync(
  new URL("../../schemas/examples/rebalance_intent.valid.json", import.meta.url),
  "utf8",
);

describe("executor HTTP API", () => {
  it("reports health", async () => {
    const res = await fetch(`${baseUrl}/health`);
    expect(await res.json()).toEqual({ status: "ok" });
  });

  it("rejects an invalid intent with 422", async () => {
    const res = await fetch(`${baseUrl}/intents`, { method: "POST", body: "{}" });
    expect(res.status).toBe(422);
  });

  it("answers a valid intent with a schema-valid rejected report until execution exists", async () => {
    const res = await fetch(`${baseUrl}/intents`, { method: "POST", body: intent });
    expect(res.status).toBe(501);
    const report = (await res.json()) as { status: string; intent_id: string };
    expect(report.status).toBe("rejected");
    expect(report.intent_id).toBe(JSON.parse(intent).intent_id);
  });
});
