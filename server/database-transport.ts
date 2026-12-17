/** Keep local development connections off Neon's WebSocket transport. */
export function usesLocalPostgres(databaseUrl: string, nodeEnv: string): boolean {
  if (nodeEnv !== 'development') return false;
  try {
    const url = new URL(databaseUrl);
    return url.protocol === 'postgresql:'
      && ['localhost', '127.0.0.1', '[::1]'].includes(url.hostname);
  } catch {
    return false;
  }
}
