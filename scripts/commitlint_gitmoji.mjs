#!/usr/bin/env node
import { readFileSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { dirname, join } from 'node:path';

const here = dirname(fileURLToPath(import.meta.url));
const catalogPath = process.env.GITMOJI_CATALOG ?? join(here, '..', 'assets', 'gitmojis.json');
const catalog = JSON.parse(readFileSync(catalogPath, 'utf8'));
const allowed = new Set(catalog.gitmojis.flatMap((gitmoji) => [gitmoji.code, gitmoji.emoji, gitmoji.emoji.replace(/\uFE0F$/, '')]));

const args = process.argv.slice(2);
const requireGitmoji = args.includes('--require-gitmoji');
const rangeIndex = args.indexOf('--range');
let messages;

if (rangeIndex !== -1) {
  const base = args[rangeIndex + 1];
  const head = args[rangeIndex + 2];
  const log = execFileSync('/usr/bin/git', ['log', '--format=%B%x1e', `${base}..${head}`], { encoding: 'utf8' });
  messages = log.split('\x1e').map((message) => message.replace(/^\n+/, '')).filter(Boolean);
} else if (args.includes('--last')) {
  messages = [execFileSync('/usr/bin/git', ['log', '-1', '--format=%B'], { encoding: 'utf8' })];
} else {
  messages = [readFileSync(0, 'utf8')];
}

for (const message of messages) {
  const firstLine = message.split(/\r?\n/, 1)[0];
  const match = firstLine.match(/^(\p{Extended_Pictographic}(?:\uFE0F|\p{Emoji_Modifier})?(?:\u200D\p{Extended_Pictographic}(?:\uFE0F|\p{Emoji_Modifier})?)*|:[a-z0-9_-]+:)[ \t]*/u);
  const clean = match
    ? allowed.has(match[1])
      ? message.slice(match[0].length)
      : (() => {
          console.error(`Gitmoji not allowed: ${match[1]}`);
          process.exit(1);
        })()
    : requireGitmoji
      ? (() => {
          console.error('Gitmoji required');
          process.exit(1);
        })()
      : message;

  try {
    execFileSync(process.execPath, [join(here, '..', 'node_modules', '@commitlint', 'cli', 'cli.js')], {
      input: clean,
      stdio: ['pipe', 'inherit', 'inherit'],
    });
  } catch (error) {
    process.exit(error.status || 1);
  }
}
