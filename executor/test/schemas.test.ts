import { readFileSync } from "node:fs";
import { describe, expect, it } from "vitest";
import { intentSemanticErrors, validateIntent, validateReport, type RebalanceIntent } from "../src/schemas.js";

const example = (name: string): unknown =>
  JSON.parse(readFileSync(new URL(`../../schemas/examples/${name}.json`, import.meta.url), "utf8"));

describe("shared schema examples", () => {
  it("accepts the valid intent", () => {
    const intent = example("rebalance_intent.valid");
    expect(validateIntent(intent), JSON.stringify(validateIntent.errors)).toBe(true);
    expect(intentSemanticErrors(intent as RebalanceIntent)).toEqual([]);
  });

  it("accepts the valid report", () => {
    const report = example("execution_report.valid");
    expect(validateReport(report), JSON.stringify(validateReport.errors)).toBe(true);
  });

  it("flags weights that do not sum to 1", () => {
    const intent = { ...(example("rebalance_intent.valid") as RebalanceIntent), target_weights: [0.5, 0.5, 0.5] };
    expect(intentSemanticErrors(intent)).toContain("target_weights must sum to 1");
  });

  it("rejects a malformed address", () => {
    const intent = { ...(example("rebalance_intent.valid") as RebalanceIntent), account: "0x123" };
    expect(validateIntent(intent)).toBe(false);
  });
});
