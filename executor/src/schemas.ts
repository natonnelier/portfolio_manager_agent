/**
 * TS side of the Python <-> TS contract. The JSON Schemas in ../../schemas are the
 * source of truth; these types mirror them and the validators load them directly.
 */
import { readFileSync } from "node:fs";
import { Ajv2020 } from "ajv/dist/2020.js";
import addFormatsModule from "ajv-formats";

export type Address = `0x${string}`;
export type Hex32 = `0x${string}`;

export interface RebalanceIntent {
  intent_id: string;
  created_at: string;
  model_version: string;
  account: Address;
  assets: Address[];
  target_weights: number[];
  max_slippage_bps: number;
  deadline: number;
  nonce: number;
}

export interface Fill {
  sell_token: Address;
  buy_token: Address;
  sell_amount: string;
  buy_amount: string;
  slippage_bps?: number | null;
}

export type ExecutionStatus = "executed" | "reverted" | "rejected" | "expired";

export interface ExecutionReport {
  intent_id: string;
  status: ExecutionStatus;
  reason?: string | null;
  user_op_hash?: Hex32 | null;
  tx_hash?: Hex32 | null;
  block_number?: number | null;
  gas_cost_wei?: string | null;
  fills: Fill[];
  realized_weights: number[];
}

const SCHEMAS_DIR = new URL("../../schemas/", import.meta.url);

function loadSchema(name: string): object {
  return JSON.parse(readFileSync(new URL(`${name}.schema.json`, SCHEMAS_DIR), "utf8")) as object;
}

// ajv-formats is CommonJS: depending on the loader its plugin is the module itself
// or its `default` property.
type FormatsPlugin = (ajv: Ajv2020) => Ajv2020;
const formatsModule = addFormatsModule as unknown as FormatsPlugin & { default?: FormatsPlugin };
const addFormats: FormatsPlugin = formatsModule.default ?? formatsModule;

const ajv = new Ajv2020({ allErrors: true });
addFormats(ajv);

export const validateIntent = ajv.compile<RebalanceIntent>(loadSchema("rebalance_intent"));
export const validateReport = ajv.compile<ExecutionReport>(loadSchema("execution_report"));

const WEIGHT_SUM_TOLERANCE = 1e-6;

/** Semantic checks JSON Schema cannot express (kept identical to pm_core.schemas). */
export function intentSemanticErrors(intent: RebalanceIntent): string[] {
  const errors: string[] = [];
  if (intent.assets.length !== intent.target_weights.length) {
    errors.push("assets and target_weights must have the same length");
  }
  const sum = intent.target_weights.reduce((a, b) => a + b, 0);
  if (Math.abs(sum - 1) > WEIGHT_SUM_TOLERANCE) {
    errors.push("target_weights must sum to 1");
  }
  return errors;
}
