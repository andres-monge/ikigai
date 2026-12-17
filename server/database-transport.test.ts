import { describe, expect, it } from 'vitest';
import { usesLocalPostgres } from './database-transport';

describe('local database transport boundary', () => {
  it.each(['localhost', '127.0.0.1', '[::1]'])('uses PostgreSQL directly for development on %s', (host) => {
    expect(usesLocalPostgres(`postgresql://local@${host}:55432/nami_local`, 'development')).toBe(true);
  });

  it.each(['production', 'test'])('leaves %s transport selection unchanged', (mode) => {
    expect(usesLocalPostgres('postgresql://local@localhost/nami_local', mode)).toBe(false);
  });

  it.each([
    'postgresql://user@example.neon.tech/neondb',
    'postgresql://user@localhost.example.com/db',
    'https://localhost/db',
    'not-a-url',
  ])('does not select the local driver for %s', (url) => {
    expect(usesLocalPostgres(url, 'development')).toBe(false);
  });
});
