// Run HyperFrames 0.10.2 against this project at its approved local origin.
// This adapter is loaded only during this CLI invocation and its Node workers.
import { readFileSync } from 'node:fs';
import { createRequire, registerHooks } from 'node:module';
import { fileURLToPath, pathToFileURL } from 'node:url';

const require = createRequire(import.meta.url);
const packageURL = pathToFileURL(require.resolve('hyperframes/package.json'));
const distribution = new URL('dist/', packageURL);
const project = fileURLToPath(new URL('../../', import.meta.url));
const origin = 'http://127.0.0.1:5174';

// The 0.10.2 CLI exposes --port for preview only. Supply the same explicit
// file-server settings to its snapshot/check server and its two render bundles.
const edits = new Map([
  ['chunk-363QWS4G.js', [
    ['const port = await listenOnBrowserSafePort(server, "127.0.0.1").then((bound) => bound || Promise.reject(new Error(bindErrorMessage))).catch((error) => {\n    if (REFUSED_LISTEN.has(error.code ?? "")) return 0;\n    throw error;\n  });',
     `const port = await new Promise((resolve, reject) => {
    server.once("error", reject);
    server.listen(5174, "127.0.0.1", () => resolve(server.address().port));
  });`],
  ]],
  ['chunk-4P3KAVQM.js', [
    ['} = options;\n  const preHeadScripts = [\n    HF_EARLY_STUB,', '} = { ...options, port: 5174 };\n  const preHeadScripts = [\n    HF_EARLY_STUB,'],
    ['url: `http://localhost:${boundPort}`', 'url: `http://127.0.0.1:${boundPort}`'],
  ]],
  ['chunk-JFOLKART.js', [
    ['} = options;\n  const headScripts = options.headScripts ?? [];\n  const bodyScripts = options.bodyScripts ?? [];', '} = { ...options, hostname: "127.0.0.1", port: 5174 };\n  const headScripts = options.headScripts ?? [];\n  const bodyScripts = options.bodyScripts ?? [];'],
    ['const url = `http://localhost:${actualPort}`;', 'const url = `http://127.0.0.1:${actualPort}`;'],
  ]],
].map(([file, changes]) => [new URL(file, distribution).href, changes]));

function configuredSource(url, source) {
  for (const [original, configured] of edits.get(url)) {
    if (source.indexOf(original) < 0 || source.indexOf(original) !== source.lastIndexOf(original)) {
      throw new Error(`Local port adapter does not match the installed ${new URL(url).pathname.split('/').pop()}`);
    }
    source = source.replace(original, () => configured);
  }
  return source;
}

if (JSON.parse(readFileSync(packageURL, 'utf8')).version !== '0.10.2') {
  throw new Error('Review the local port settings for the installed HyperFrames version.');
}
registerHooks({
  load(url, context, nextLoad) {
    const result = nextLoad(url, context);
    if (!edits.has(url)) return result;
    return { ...result, source: configuredSource(url, Buffer.from(result.source).toString('utf8')) };
  },
});

if (process.argv[1] && pathToFileURL(process.argv[1]).href === import.meta.url) {
  for (const url of edits.keys()) configuredSource(url, readFileSync(new URL(url), 'utf8'));
  const [command, ...args] = process.argv.slice(2);
  if (command === 'preflight') {
    console.log(`HyperFrames 0.10.2 local project server configuration verified for ${origin}`);
  } else {
    if (!['check', 'render', 'snapshot'].includes(command)) {
      throw new Error('Choose preflight, check, render or snapshot.');
    }
    const cli = new URL('bin/hyperframes.mjs', packageURL);
    process.chdir(project);
    // CI mode keeps the checker in this process instead of using a prewarmed daemon.
    Object.assign(process.env, {
      CI: '1',
      HYPERFRAMES_NO_PREVIEW_DISCOVERY: '1',
      HYPERFRAMES_NO_TELEMETRY: '1',
      HYPERFRAMES_NO_UPDATE_CHECK: '1',
      HYPERFRAMES_NO_ORPHAN_CLEANUP: '1',
      NODE_OPTIONS: [process.env.NODE_OPTIONS, `--import=${import.meta.url}`].filter(Boolean).join(' '),
    });
    process.argv = [process.execPath, fileURLToPath(cli), command, '.', ...args];
    await import(cli);
  }
}
