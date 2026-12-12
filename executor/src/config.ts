/** Runtime configuration from the environment (see ../.env.example). */
export interface ExecutorConfig {
  port: number;
  rpcUrl: string | undefined;
  bundlerUrl: string | undefined;
}

export function loadConfig(env: NodeJS.ProcessEnv = process.env): ExecutorConfig {
  return {
    port: Number(env.PORT ?? 8080),
    rpcUrl: env.RPC_URL,
    bundlerUrl: env.BUNDLER_URL,
  };
}
